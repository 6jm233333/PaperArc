---
name: paperarc-discovery
description: Find and verify scientific literature, benchmark related methods, assess publication venue fit, and prepare citations and bibliographies.
---

# Literature and publication fit

## Search and read

Search from three complementary angles: the research task, the mathematical or methodological mechanism, and the dataset or application setting. Trace influential references and later works that cite them. For full-paper revision, select around 8–12 representative papers and read the closest 3–5 full texts where available.

Use direct sources such as publisher pages, conference proceedings, DOI registries, Crossref, OpenAlex, DBLP and subject indexes. Record title, authors, year, venue, DOI or stable URL. Distinguish conference papers, published journal articles and preprints. Verify the argument's key claim in the original paper's definition, method, table, figure or theorem.

Choose papers for technical relevance. For award-winning examples, consult the coordinator's paper library if installed and open the original publication. Compare their problem framing, actual evaluation and visual composition with the current manuscript.

| Reference | Task and conditions | Contribution | Evidence location | Relevance to this study |
| --- | --- | --- | --- | --- |
| Published work | Information and setting | New finding or mechanism | Figure/table/theorem | Direct comparison or background |

## Venue fit

Read the current official author instructions and templates for the submission track. Check article type, deadlines, page limit and what counts toward it, anonymity, citation style, supplement rules, figure formats and fees. Verify CAS and JCR classifications, CCF category and indexing using appropriate current sources when relevant. Match venue scope and accepted research types to the manuscript's scientific contribution and evidence.

## References

- Place each citation beside the claim it supports. Group representative studies by technical or scientific theme.
- Keep citation metadata consistent. Deduplicate versions and identify the published form when available.
- For numeric styles, number by first appearance when the venue uses citation order. For author-date styles, follow the official ordering.
- For an independent supplement, include works cited within it and apply its own prescribed numbering; for a shared bibliography, follow the template's shared mapping.
- Include citations in prose, captions, notes and appendices; rebuild the bibliography and inspect the compiled document.

### Example

A supplement cites B, D, B and A, with independent first-appearance numbering. Its bibliography is B, D, A; the citation sequence is [1], [2], [1], [3]. The main document retains its own mapping.

The optional [citation order helper](bib_order.py) reads citation keys from a compiled BibTeX AUX file:

```bash
python bib_order.py supplement.aux
```

Deliver a verified comparison, venue recommendation or revised bibliography according to the request.
