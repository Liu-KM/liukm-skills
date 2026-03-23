# Citation Workflow

Follow this sequence whenever citation accuracy matters.

## Step 1: Classify The Task

Decide whether you are doing one of these:
- DOI verification
- title verification
- arXiv verification
- claim-to-citation grounding
- BibTeX recovery for an existing citation

## Step 2: Verify Identity

- For DOI: resolve DOI metadata and fetch BibTeX if possible.
- For arXiv: fetch arXiv metadata and DOI if available.
- For title: search Crossref and only accept a match when title, authors, and year are plausible together.

## Step 3: Fetch Metadata Safely

Capture:
- title
- authors
- year
- venue
- DOI
- BibTeX if available

If BibTeX cannot be fetched but metadata is verified, keep the entry as `partial`.

## Step 4: Bind To Claims

When a citation is meant to support a manuscript claim, record:
- which claim it supports
- what kind of support it provides
- whether the support is direct, partial, or only contextual

## Step 5: Fail Conservatively

Acceptable outputs:
- verified citation with BibTeX
- partial citation with warnings
- explicit placeholder

Unacceptable output:
- fabricated citation text
- fabricated DOI
- fabricated BibTeX key/value fields
