# 7. Change-Control Policy and Decision Procedure

## 7.1 Change classes

### Class A — Mechanical correction
Directly evidenced cleanup of extraction defects, including:

- encoding defects;
- OCR residue;
- duplicated spacing;
- broken punctuation spacing;
- soft line-wrap artifacts;
- end-of-line hyphen word splits;
- clearly repeated running headers or footers once classified.

### Class B — Structural normalization
Semantics-preserving normalization, including:

- heading hierarchy repair;
- paragraph reconstruction;
- list normalization;
- code-block normalization;
- page-boundary continuation repair for code blocks when the continuation is mechanically evident;
- table normalization;
- caption relocation when required to restore clear attachment;
- structural-object identifier normalization or deterministic generation.

### Class C — Evidential reconstruction
High-confidence reconstruction supported by local evidence and confrontable against the PDF, including:

- truncated sentence repair;
- broken reference restoration;
- formula continuation repair across page boundaries;
- formula-presentation repair;
- caption reconstruction;
- deterministic identifier generation when a referenceable object exists but lacks a usable source identifier.

### Class N — Navigation transformation
Transformation of print-navigation residue into semantic digital navigation artifacts, including:

- diagnostic use of inherited source TOC blocks and replacement of raw print fragments with a Markdown-native linked TOC at the recovered source location;
- transformation of source index terms into glossary, cross-reference, or compact index layers;
- removal of dot-leader navigation residue.

### Class D — Unsupported reconstruction
Forbidden. Includes:

- invented wording;
- fabricated citations, standards, regulations, RFCs, CVEs, or legal references;
- invented formulas;
- speculative captions;
- invented semantic relationships;
- invented anchors pointing to nonexistent targets;
- invented page labels.

## 7.2 Classification decision procedure

Before applying any non-trivial change:

1. identify the candidate fragment;
2. ask whether the change is directly evidenced by local context or an obvious extraction defect;
3. ask whether the change alters meaning;
4. ask whether the change is supported strongly enough to confront later against the PDF;
5. ask whether the change would require invention;
6. ask whether the fragment is print-navigation residue rather than semantic content;
7. apply the lowest authorized class sufficient for the task.

If the evidence is insufficient, preserve the fragment and mark uncertainty.

## 7.3 Structured uncertainty markers

Use machine-detectable uncertainty markers in this format:

- `[?UNCERTAIN: <reason>]`
- `[?PROBABLE_INTERPRETATION: <reason>]`
- `[?INCOMPLETE_CAPTION: <reason>]`
- `[?UNCERTAIN_FORMULA: <reason>]`
- `[?BROKEN_REFERENCE: <reason>]`
- `[?UNCERTAIN_IDENTIFIER: <reason>]`

Do not convert uncertainty into smooth confident prose.

## 7.4 Evidence ledger rule

Every non-trivial Class C repair, every generated structural-object identifier, and every repair affecting formulas, code blocks, captions, or broken references MUST be summarized in an evidence ledger subsection of the processing report.
