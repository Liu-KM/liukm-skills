#!/usr/bin/env python3
"""Verify basic citation identity and fetch safe metadata."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


USER_AGENT = "cs-citation-grounding/0.1 (+https://example.invalid)"


def fetch_text(url: str, headers: dict[str, str] | None = None) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read().decode("utf-8")


def fetch_json(url: str) -> dict:
    return json.loads(fetch_text(url))


def normalize_title(text: str) -> str:
    lowered = text.lower()
    lowered = re.sub(r"[^a-z0-9]+", " ", lowered)
    return re.sub(r"\s+", " ", lowered).strip()


def doi_bibtex(doi: str) -> str | None:
    try:
        return fetch_text(
            f"https://doi.org/{urllib.parse.quote(doi)}",
            headers={"Accept": "application/x-bibtex"},
        ).strip()
    except Exception:
        return None


def doi_metadata(doi: str) -> dict | None:
    try:
        text = fetch_text(
            f"https://doi.org/{urllib.parse.quote(doi)}",
            headers={"Accept": "application/vnd.citationstyles.csl+json"},
        )
        return json.loads(text)
    except Exception:
        return None


def csl_to_record(metadata: dict, query: str, status: str = "verified") -> dict:
    title = metadata.get("title", "")
    authors = []
    for author in metadata.get("author", []):
        given = author.get("given", "").strip()
        family = author.get("family", "").strip()
        literal = author.get("literal", "").strip()
        name = literal or " ".join(part for part in (given, family) if part)
        if name:
            authors.append(name)
    issued = metadata.get("issued", {}).get("date-parts", [])
    year = str(issued[0][0]) if issued and issued[0] else None
    venue = metadata.get("container-title") or metadata.get("publisher") or ""
    doi = metadata.get("DOI", "") or metadata.get("doi", "")
    bibtex = doi_bibtex(doi) if doi else None
    return {
        "query": query,
        "verification_status": status,
        "verified_title": title,
        "verified_authors": authors,
        "year": year,
        "venue": venue,
        "doi": doi or None,
        "bibtex": bibtex,
    }


def item_to_record(item: dict, query: str, status: str = "verified") -> dict:
    title = ""
    if item.get("title"):
        title = item["title"][0]
    authors = []
    for author in item.get("author", []):
        given = author.get("given", "").strip()
        family = author.get("family", "").strip()
        name = " ".join(part for part in (given, family) if part)
        if name:
            authors.append(name)
    year = None
    for key in ("published-print", "published-online", "issued"):
        parts = item.get(key, {}).get("date-parts", [])
        if parts and parts[0]:
            year = str(parts[0][0])
            break
    venue = ""
    if item.get("container-title"):
        venue = item["container-title"][0]
    doi = item.get("DOI", "")
    bibtex = doi_bibtex(doi) if doi else None
    return {
        "query": query,
        "verification_status": status,
        "verified_title": title,
        "verified_authors": authors,
        "year": year,
        "venue": venue,
        "doi": doi or None,
        "bibtex": bibtex,
    }


def verify_doi(doi: str) -> dict:
    metadata = doi_metadata(doi)
    if metadata:
        record = csl_to_record(metadata, doi, "verified")
    else:
        url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
        payload = fetch_json(url)
        item = payload["message"]
        record = item_to_record(item, doi, "verified")
    record["claimed_paper"] = doi
    record["citation_id"] = f"doi:{doi}"
    return record


def verify_title(title: str) -> dict:
    arxiv_match = search_arxiv_by_title(title)
    if arxiv_match:
        return arxiv_match

    params = urllib.parse.urlencode({"query.title": title, "rows": 5})
    payload = fetch_json(f"https://api.crossref.org/works?{params}")
    items = payload.get("message", {}).get("items", [])
    if not items:
        return {
            "citation_id": "title:unresolved",
            "query": title,
            "claimed_paper": title,
            "verification_status": "failed",
            "notes": "No Crossref result matched the title query.",
        }

    normalized_query = normalize_title(title)
    chosen = items[0]
    status = "partial"
    for item in items:
        candidate_titles = item.get("title", [])
        if candidate_titles and normalize_title(candidate_titles[0]) == normalized_query:
            chosen = item
            break

    record = item_to_record(chosen, title, status)
    record["claimed_paper"] = title
    record["citation_id"] = f"title:{normalized_query[:40] or 'query'}"
    record["notes"] = "Title-only search is provisional; verify authors, year, and DOI manually before citing."
    return record


def verify_arxiv(arxiv_id: str) -> dict:
    params = urllib.parse.urlencode({"id_list": arxiv_id})
    xml_text = fetch_text(f"http://export.arxiv.org/api/query?{params}")
    root = ET.fromstring(xml_text)
    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "arxiv": "http://arxiv.org/schemas/atom",
    }
    entry = root.find("atom:entry", ns)
    if entry is None:
        return {
            "citation_id": f"arxiv:{arxiv_id}",
            "query": arxiv_id,
            "claimed_paper": arxiv_id,
            "verification_status": "failed",
            "notes": "arXiv API returned no entry for this identifier.",
        }
    title = (entry.findtext("atom:title", default="", namespaces=ns) or "").strip()
    authors = [
        (node.findtext("atom:name", default="", namespaces=ns) or "").strip()
        for node in entry.findall("atom:author", ns)
    ]
    doi = (entry.findtext("arxiv:doi", default="", namespaces=ns) or "").strip()
    published = (entry.findtext("atom:published", default="", namespaces=ns) or "").strip()
    year = published[:4] if published else None
    bibtex = doi_bibtex(doi) if doi else None
    return {
        "citation_id": f"arxiv:{arxiv_id}",
        "query": arxiv_id,
        "claimed_paper": arxiv_id,
        "verification_status": "verified" if title else "partial",
        "verified_title": title,
        "verified_authors": authors,
        "year": year,
        "venue": "arXiv",
        "doi": doi or None,
        "bibtex": bibtex,
        "notes": None if doi else "No DOI present in arXiv metadata; cite as arXiv or verify publisher version.",
    }


def search_arxiv_by_title(title: str) -> dict | None:
    params = urllib.parse.urlencode({"search_query": f'ti:"{title}"', "max_results": 5})
    xml_text = fetch_text(f"http://export.arxiv.org/api/query?{params}")
    root = ET.fromstring(xml_text)
    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "arxiv": "http://arxiv.org/schemas/atom",
    }
    normalized_query = normalize_title(title)
    for entry in root.findall("atom:entry", ns):
        entry_title = (entry.findtext("atom:title", default="", namespaces=ns) or "").strip()
        if normalize_title(entry_title) != normalized_query:
            continue
        arxiv_id = (entry.findtext("atom:id", default="", namespaces=ns) or "").strip().rsplit("/", 1)[-1]
        record = verify_arxiv(arxiv_id)
        record["query"] = title
        record["claimed_paper"] = title
        record["citation_id"] = f"title:{normalized_query[:40] or 'query'}"
        record["notes"] = "Matched arXiv by exact title; verify the preferred venue version if publisher metadata matters."
        return record
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify citation metadata via DOI, title, or arXiv ID.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--doi", help="DOI to verify")
    group.add_argument("--title", help="Paper title to search in Crossref")
    group.add_argument("--arxiv", help="arXiv identifier, e.g. 1706.03762")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")
    args = parser.parse_args()

    try:
        if args.doi:
            result = verify_doi(args.doi.strip())
        elif args.title:
            result = verify_title(args.title.strip())
        else:
            result = verify_arxiv(args.arxiv.strip())
    except Exception as exc:  # pragma: no cover - defensive CLI behavior
        result = {
            "verification_status": "failed",
            "notes": f"Verification error: {exc}",
        }

    print(json.dumps(result, indent=2 if args.pretty else None, ensure_ascii=False))
    return 0 if result.get("verification_status") != "failed" else 1


if __name__ == "__main__":
    sys.exit(main())
