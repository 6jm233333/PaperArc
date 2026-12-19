---
name: paperarc-discovery
description: Find and verify scientific literature, benchmark related methods, assess publication venue fit, and prepare citations and bibliographies.
---

# Literature and publication fit

Turn a research question into a short set of verified comparisons, a ranked venue recommendation, or a corrected bibliography.

## Start from the requested outcome

| Request | Minimum input | Output |
| --- | --- | --- |
| Verify a claim | Exact sentence and any cited source | Source passage and revised wording if needed |
| Compare related work | Research question, task, method, and a seed paper or terms | Closest comparisons and a grounded statement of what differs |
| Choose a venue | Current abstract or manuscript, contribution type, and practical constraints | First choice, backup, and the changes each requires |
| Repair references | Target document, bibliography, citation style, and whether the supplement is separate | Updated source and verified citation mapping |

Use the supplied manuscript as the working version. For a narrow request, search and revise only the affected claim, section, or file.

## Find the closest work

1. Write one sentence describing the task, available inputs, intended outcome, and key assumption. Extract synonyms for the task and for the methodological mechanism.
2. Search independently by task, mechanism, and dataset or application. For each angle, start with one focused query and add terminology found in relevant abstracts.
3. Trace references backward to foundational work and citations forward to follow-ups. Use proceedings, publisher pages, repositories, or disciplinary indexes for discovery.
4. For a focused comparison, start with the two or three closest studies. For a full paper, collect roughly 8 to 12 representative works and read the closest 3 to 5 in full where available.
5. Collapse preprints and published papers into one record when they describe the same work. Use the publication supporting the claim and note substantive differences between versions where relevant.

### Compare like with like

| Category | Inspect in the original work | Carry forward |
| --- | --- | --- |
| Benchmark | Split, input visibility, label definition, metric, denominator | Which results can be compared directly |
| Method | Required inputs, training signals, comparator, runtime setting | Whether it is runnable as a baseline under the current setup |
| Theory | Assumptions, estimand, quantifiers, attainable cases | Exactly where the results overlap or differ |

Record author, year, venue, publication status, DOI or stable URL, and the section, theorem, figure, or table supporting the relevant claim. Use titles and abstracts to screen papers; verify exact empirical or theoretical claims in the full text. When only the abstract is available, cite only what it establishes. If a source supports a narrower claim, narrow the sentence or locate stronger evidence.

When comparing numbers, check population, split, inputs, evaluation unit and metric. Mark mismatches as contextual comparisons. Use one sentence per theme to explain what earlier work establishes and which assumption or question the manuscript addresses.

For article structure and visual precedents, start with the reading protocol in PaperArc’s optional award library. For example, the EMNLP cases include a calibration study for comparing operating points and a search study for separating build cost from query cost. Use the original publication to see how each comparison was presented.

## Recommend a venue

1. Identify the manuscript's main contribution and strongest evidence. Use the current draft to judge what it already supports.
2. Open the current author instructions for each candidate track. Check eligibility, article type, deadlines and time zone, page accounting, anonymity, supplements, figure formats, charges, and presentation or registration requirements.
3. Read two or three recent papers from that track that make a similar kind of contribution. Compare expected baselines, evaluations, and manuscript length.
4. Verify requested indexing or classification with current sources. Distinguish venue classification, track status, and an institution's recognition rules.
5. Rank one first choice and one backup. For each, state the fit, the most consequential weakness, and the smallest worthwhile revision. Distinguish mandatory costs from optional open access.

## Repair citations

Put each citation next to the clause it supports. Check author spelling, title, year, venue, pages or article number, and persistent identifier against a reliable record. Preserve citation locators and keys when possible.

- **First-appearance numbering:** read citations in the order the document produces them, including captions, table notes, and appendices.
- **Author-date style:** apply the venue's bibliography ordering and same-author/same-year disambiguation.
- **Separate supplement bibliography:** include only sources cited by the supplement and number them independently if the template requires it.
- **Shared bibliography:** preserve the shared citation mapping and apply the venue's build procedure.

Rebuild with the project's bibliography tool and check the output for unresolved entries, duplicates, and references without a citation where the style excludes them. The optional [citation order helper](bib_order.py) reads citation keys from a compiled BibTeX AUX file:

```bash
python bib_order.py supplement.aux
```

## Worked example: compare a missing-data result and repair its supplement

A manuscript estimates whether a record can be uniquely identified when a source hides attribute rows. A candidate visual benchmark measures ranking accuracy on fully visible records. Inspect its protocol: every candidate attribute is supplied, so the paper can help describe the full-information setting. Seek a closer comparator by searching partial observability and interactive identification, then record which features are available at decision time. Keep leaderboard scores in the contextual column until the assumptions and metric match.

The standalone supplement cites B, D, B, and A. Under independent first-appearance numbering, its bibliography becomes B, D, A and the citations become [1], [2], [1], [3]. Recompile the supplement and preserve the main document's reference numbering.

In PaperArc’s optional case library, see C03 and C04 for comparison and supplement variants, and use T03 from the central templates for a reusable comparison table.

## Deliver

Provide the requested evidence table or corrected files. Lead with the answer: the closest comparator and what differs, the recommended venue and why, or what changed in the bibliography.
