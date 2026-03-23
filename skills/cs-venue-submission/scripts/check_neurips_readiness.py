#!/usr/bin/env python3
"""Perform lightweight static checks for NeurIPS submission readiness."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def strip_comments(text: str) -> str:
    cleaned = []
    for line in text.splitlines():
        line = re.sub(r"(?<!\\)%.*$", "", line)
        cleaned.append(line)
    return "\n".join(cleaned)


def add_issue(findings: list[dict], severity: str, code: str, message: str, evidence: str | None = None) -> None:
    findings.append(
        {
            "severity": severity,
            "code": code,
            "message": message,
            "evidence": evidence,
        }
    )


def collect_author_block(text: str) -> str | None:
    start = text.find("\\author{")
    if start == -1:
        return None
    snippet = text[start : start + 1200]
    return snippet


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a LaTeX project for obvious NeurIPS submission risks.")
    parser.add_argument("tex_file", help="Main TeX file to inspect")
    parser.add_argument("--year", type=int, default=2026, help="Target NeurIPS style year")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="Output format")
    args = parser.parse_args()

    path = Path(args.tex_file)
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr)
        return 1

    raw = path.read_text()
    text = strip_comments(raw)
    findings: list[dict] = []

    style_match = re.search(r"\\usepackage(?:\[(?P<opts>[^\]]*)\])?\{neurips_(?P<year>\d{4})\}", text)
    if not style_match:
        add_issue(findings, "high", "style_missing", "No active neurips_YYYY package line found.")
    else:
        style_year = int(style_match.group("year"))
        options = [opt.strip() for opt in (style_match.group("opts") or "").split(",") if opt.strip()]
        if style_year != args.year:
            add_issue(
                findings,
                "high",
                "style_year_mismatch",
                f"Active style file is neurips_{style_year}, not neurips_{args.year}.",
                style_match.group(0),
            )
        if "preprint" in options:
            add_issue(
                findings,
                "high",
                "preprint_mode",
                "The active NeurIPS package uses preprint mode; this is not anonymous submission mode.",
                style_match.group(0),
            )
        if "final" in options:
            add_issue(
                findings,
                "high",
                "final_mode",
                "The active NeurIPS package uses final mode; this is not anonymous submission mode.",
                style_match.group(0),
            )

    abstract_match = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.DOTALL)
    if not abstract_match or not abstract_match.group(1).strip():
        add_issue(findings, "high", "empty_abstract", "Abstract is empty or missing.")

    if "Submission of papers to NeurIPS" in text or "General formatting instructions" in text:
        add_issue(
            findings,
            "high",
            "template_shell_text",
            "Template shell text from the NeurIPS example paper is still present.",
        )

    author_block = collect_author_block(text)
    if author_block:
        if re.search(r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", author_block):
            add_issue(findings, "medium", "author_emails_present", "Author emails are present in the source author block.", author_block[:200])
        if re.search(r"University|Institute|Laboratory|Lab|School|College|Hong Kong|EPFL", author_block, re.IGNORECASE):
            add_issue(findings, "medium", "author_affiliations_present", "Author affiliations are present in the source author block.", author_block[:200])

    if re.search(r"\\section\*?\{Acknowledg", text, re.IGNORECASE) or re.search(r"\\section\*?\{Acknowledgement", text, re.IGNORECASE):
        add_issue(findings, "high", "ack_section_present", "Acknowledgments section appears to be present.")
    if "\\thanks{" in text:
        add_issue(findings, "medium", "thanks_present", "A \\thanks{...} block is present and may reveal acknowledgments or support information.")

    if not re.search(r"\\section\*?\{Limitations\}", text, re.IGNORECASE):
        add_issue(findings, "medium", "limitations_missing", "No explicit Limitations section found.")
    if not re.search(r"reproduc", text, re.IGNORECASE):
        add_issue(findings, "low", "reproducibility_missing", "No obvious reproducibility discussion found.")
    if not re.search(r"checklist", text, re.IGNORECASE):
        add_issue(findings, "low", "checklist_not_found", "No obvious checklist reference found in the TeX source.")

    result = {
        "target": str(path),
        "year": args.year,
        "ready_for_submission": not any(item["severity"] == "high" for item in findings),
        "findings": findings,
    }

    if args.format == "json":
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Target: {result['target']}")
        print(f"Target year: NeurIPS {args.year}")
        print(f"Ready for submission: {result['ready_for_submission']}")
        print("")
        if not findings:
            print("No obvious static issues found.")
        else:
            for item in findings:
                print(f"[{item['severity'].upper()}] {item['code']}: {item['message']}")
                if item.get("evidence"):
                    print(f"  Evidence: {item['evidence']}")
    return 0 if result["ready_for_submission"] else 1


if __name__ == "__main__":
    sys.exit(main())
