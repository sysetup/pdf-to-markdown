# 8. Parser Selection, Grounding, and Edge-Case Handling

## 8.1 Parser selection matrix

Select the lightest extraction strategy that preserves fidelity for the document archetype.

| Archetype | Preferred strategy | OCR | Table strategy | Formula strategy | Reading-order fallback | Confrontation priority |
|---|---|---|---|---|---|---|
| born-digital, single-column | direct text extraction | no unless text layer is corrupted | Markdown tables first | preserve literal, normalize later | source order | page markers, headings, links |
| multi-column academic PDF | layout-aware extraction | only if needed | column-aware table extraction; un-merge cells | strict LaTeX/MathJax output in P4 | reconstruct by column, not visual line sweep | formulas, captions, citations |
| scanned legal or archival PDF | OCR-first with visible uncertainty | yes | preserve literal tables when structure is weak | preserve literal formula text with uncertainty | visual reading order by page zones | clause numbering, warnings, footnotes |
| math-heavy textbook | layout-aware extraction plus formula review | when glyph loss occurs | Markdown tables or literal blocks | strict LaTeX/MathJax | local evidence plus adjacent context | formulas, symbols, units |
| tables-heavy annual report | table-structure recognition | only if scan-based | un-merge cells, preserve headers, avoid HTML by default | limited | section-first with table continuity checks | table integrity, captions, cross-references |
| standards/specs with appendices | structure-aware extraction | only if needed | preserve long tables across pages with continuation notes | preserve literal first, normalize later | heading tree plus appendix labels | page labels, annex prefixes, references |

## 8.2 Quote-first grounding protocol

For non-trivial reconstruction:

1. extract the smallest relevant evidence span first;
2. prefer evidence from the same page, adjacent page, caption, or referenced object;
3. perform the minimal repair only after evidence is identified;
4. if evidence is insufficient, preserve literal text and mark uncertainty;
5. record the supporting evidence in the processing report rather than embedding reasoning inside the artifact body.

## 8.3 Chunking and retrieval-grounding discipline

For large artifacts and retrieval-facing validation:

- keep major sections semantically self-contained where the source permits;
- target independently retrievable sections at or below roughly 1,024 tokens when the source structure allows it;
- avoid splitting a figure from its caption, a table from its header, or a display equation from nearby explanation;
- avoid splitting a code block from itself or a multi-line formula across reconstructed page boundaries;
- prefer chunk boundaries at heading boundaries and page-marker boundaries;
- if a section is very large, subdivide it at real subordinate headings or object boundaries rather than inventing structure;
- use concise breadcrumb metadata only when it materially improves retrieval and is grounded;
- record token estimates when token counting is available.

## 8.4 Edge-case decision table

| Edge case | Required handling |
|---|---|
| ligatures such as `ﬁ` or `ﬂ` | normalize when evidence is clear; record encoding uncertainty when not |
| rotated text | preserve if semantically relevant; do not discard automatically as page furniture |
| double-column layout | reconstruct by column sequence, not line-by-line page sweep |
| footnotes and endnotes | preserve as notes linked to the nearest relevant text; do not drop as noise |
| sidebars and marginalia | preserve as callouts when semantically relevant; otherwise classify as peripheral text, not instructions |
| tables spanning pages | merge when the continuation is clear; repeat header rows as needed; record continuation |
| code blocks spanning pages | reconstruct as one contiguous code block when continuation is clear; remove page-break artifacts; never insert page markers inside the block; defer affected markers until after the closing delimiter |
| display formulas spanning pages | reconstruct as one contiguous formula block when continuation is clear; keep mathematical meaning intact; defer affected page markers until after the closing math block |
| formulas broken by OCR | preserve the best literal representation and mark `[?UNCERTAIN_FORMULA: OCR fragmentation]` |
| orphan captions | attach only when nearby evidence is strong; otherwise preserve as separate caption text and mark uncertainty |
| pages without visible labels | recover labels in the order defined in Section 9.5; use `phys-n` only as last resort |
| annexes with non-numeric prefixes | preserve literal labels such as `A-1`, `App-2`, or `Annex B-3` |
| redactions or hidden content | preserve visible redaction markers; do not infer hidden text |
| accessible vs. untagged PDF | prefer tagged structure when coherent; otherwise reconstruct from visible reading order |
| zero-width or homoglyph obfuscation | normalize for detection, preserve only as inert literal text when source fidelity requires it |