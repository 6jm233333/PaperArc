---
name: paperarc-discovery
description: "Find and verify research literature, compare related methods, check target venue requirements, and fix manuscript or supplement citations and bibliographies."
---

# Discovery: Literature and venue fit

1. Identify the field, paper type, venue/track and submission stage. Check current official author instructions and authentic published PDFs. Separate rules from customary presentation; verify anonymity, page limits, reference style, supplement conventions and fees only where relevant.
2. Search by the actual task, closest mathematical or methodological structure, and comparable data/evaluation; follow seminal papers and recent work in both citation directions. For a deep pass, target 8 to 12 relevant papers and read 3 to 5 full texts when access permits; for local edits search only what is needed.
3. Prefer primary evidence from publishers, proceedings, DOI registries and discipline indexes. Read the actual definitions, assumptions, conclusions and comparable performance to establish novelty and support. Distinguish published, accepted and preprint status.
4. Match each citation to the particular claim it supports. Verify author order, title, venue, year, volume, pages/article number and DOI. Deduplicate bibliography entries, retain cited works, and preserve their meaningful citations throughout the text. Align every claim with its supporting evidence.
5. Follow the official reference style. For an independently numbered supplement, retain only cited items and number in first-appearance order. For a shared bibliography, preserve its mapping. Identify citation IDs from the bibliography commands and distinguish them from mathematical expressions. Rebuild bibliography and check the actual output if changing source.
6. For a venue recommendation, rank topical fit and article evidence before prestige. Use current authoritative listings for indexing, rankings, fees and deadlines.

For concrete search strategies, comparison of accepted-paper structure, citation placement and handling main/supplement bibliographies, read [the detailed guide](references/guide.md). Use an available academic search tool, official publisher pages and accessible PDFs; no third-party named skill is required.

## Concrete search and bibliography workflow
Build queries around (1) the exact research problem and object, (2) the mathematical or methodological mechanism and its synonyms, (3) the nearest datasets or evaluation setting. Use a general scholarly index for discovery and publisher/DOI or field-specific sources for confirmation. Refine with backward and forward citation traversal when the closest predecessor is unclear. Use relevant findings and comparable conditions to select the citations that advance the paper’s argument.

For BibTeX manuscripts that already compile, [scripts/bib_order.py](scripts/bib_order.py) lists ordered citation keys from an actual.aux file, including nested auxiliary files. Use it on a compiled BibTeX main or supplement build with explicit citation keys, retain the cited entries, and rebuild with the correct style. For Biber use the actual.bcf and biber output; for Word use its citation manager. For an independent numbered supplement, verify first citations after compiling. Shared styles retain the intended mapping.
