---
name: paperarc-submit
description: Revise manuscripts from reviewer comments, prepare supplementary materials, reconcile references, and assemble publication-ready files.
---

# Revision and submission

Turn review comments and venue instructions into a revised manuscript, a point-by-point response, and the files the publisher requests. Use only the steps needed for the requested deliverable.

## Gather the inputs

- The designated manuscript and supplement, preferably editable source with the build command.
- The decision letter, reviewer comments, and any venue-provided response template.
- Available experiment outputs, author-confirmed statements, and figure or table source files relevant to the request.
- The article type, track, and submission stage: initial, revision, or final production.

Use the manuscript as supplied. If only a PDF is available, provide exact replacement passages with page and section locations or produce the requested standalone response letter.

## Turn comments into edits

1. Keep the editor's and reviewers' order. For a comment with separate requests, identify its parts and answer each distinctly.
2. Locate the affected claims and attachments. For a numerical claim, find the underlying result, analysis unit, comparator, and any affected caption, table, or supplement.
3. Determine the smallest change that answers the comment, then decide which other passages must move with it:

| Comment asks for | Resolve with |
| --- | --- |
| Clarification | A definition, method detail, or sentence tied to the existing evidence |
| Different comparison | The existing matched analysis if available; otherwise explain which comparison the current data support |
| Additional experiment | A completed result with its design and location, or a narrower claim when the requested evidence is unavailable |
| Correction | The verified value or wording at every affected location |
| Presentation change | The smallest layout or wording edit that meets the request |

4. Draft the edits, update affected dependencies, build the manuscript, and record final locations. Keep unrelated sections as supplied.
5. Answer each comment directly. State what was changed, give the evidence or reasoning, and cite the exact section, figure, table, page, or final line range.

**Comment [number]:** Quote the original comment.

**Response:** Give the answer first. Explain the completed change and supporting evidence.

**Change in manuscript:** Specify the final location. Quote brief replacement text if it helps the reviewer find the edit.

When reviewers make conflicting requests, explain the chosen resolution and refer back to the relevant response. For missing evidence and cross-file changes, see C17 and C18 in PaperArc’s optional case library.

## Assemble main and supplemental material

- Keep the research question, core definitions, main result, and evidence needed to interpret it in the main paper.
- Use the supplement for extended proofs, detailed protocols, longer tables, and secondary analyses. In the main paper, point to the exact supplemental item.
- Match definitions, cohort counts, analysis units, notation, metrics, comparison groups, and figure or table references. Where denominators legitimately differ, name the population for each.
- Follow the venue's rules for shared or standalone references. Rebuild any affected bibliography and check for unresolved citations. If installed, use the “Repair citations” section of `paperarc-discovery` for separate or shared numbering.
- When comparing your manuscript against a published example, use the reading protocol in PaperArc’s optional award library for scientific presentation and the publisher's current instructions for file and format requirements.

## Prepare the required files

| Stage | Check first | Typical handoff |
| --- | --- | --- |
| Initial submission | Track, length, anonymity, and supplements | Manuscript PDF, supplemental files, and any required submission statements |
| Revision | Decision-letter instructions and deadline | Response letter, clean and marked manuscripts if required, updated supplement |
| Final production | Accepted content, metadata, rights, and figure requirements | Final PDF, editable sources, figures, bibliography, and venue-required forms |

Check the current official instructions for page limits and what counts, filenames, source archives, artwork, and any clean or marked-copy rules. Use author-confirmed names, order, affiliations, correspondence, funding, ethics, conflicts, licenses, and code or data availability where required. Match information across document and submission metadata. Apply double-blind handling to all files the venue sends to reviewers when the policy calls for it.

Build the exact files being delivered with the project's commands. Inspect changed pages at publication size, resolve missing references or assets, and check that marked and clean versions contain the same scientific content. For full submission packages, use T18 to T20 in PaperArc’s optional central templates to keep the letter, supplement, and file list aligned.

## Worked example: clarify two different sample sizes

**Comment:** The Methods reports 120 participants, while Figure 2 includes 113. Please explain the discrepancy.

The supplied cohort record shows that 120 participants enrolled and 7 lacked the outcome required for this comparison. Keep 120 as the enrollment count and 113 as the complete-case denominator. Add the exclusion to Methods, put the analysis denominator in the caption, and update the relevant supplemental flow table. Keep unrelated analyses at their documented denominators.

**Response:** The study enrolled 120 participants. Figure 2 includes the 113 with an observed outcome; seven participants were excluded from this comparison because their outcomes were missing. We now state the exclusion in Section 3.2 and report the analysis denominator in Figure 2 and Table S1.

## Deliver

Return the requested files and a short handoff naming their roles. Mention any decisions the author still needs to make, such as confirming the corresponding author or selecting an optional access route. Give the author files ready to review and submit.
