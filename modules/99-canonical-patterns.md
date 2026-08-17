# 13. Canonical Patterns and Anti-Patterns

These are reference implementations. Use them when they fit the source and the current phase.

## 13.1 Page marker

**Correct**

```md
<a id="pdf-page-iv"></a>
<!-- PDF page iv -->
<a id="pdf-page-27"></a>
<!-- PDF page 27 -->
<a id="pdf-page-a-1"></a>
<!-- PDF page A-1 -->
<a id="pdf-page-phys-12"></a>
<!-- PDF page phys-12 -->
```

**Incorrect**

```md
<!-- page 27 -->
### [Page 27]
<!-- PDF Page 27 -->
<!-- missing linkable page anchor -->
```

## 13.2 Explicit anchor and heading

**Correct**

```md
<a id="2-1-network-layer"></a>
## 2.1 Network Layer
```

**Incorrect**

```md
## 2.1 Network Layer
<!-- relying on renderer-generated heading IDs -->
```

## 13.3 TOC entry

**Correct**

```md
## Table of Contents

- [2.1 Network Layer](#2-1-network-layer) - p. 27 - Packet forwarding fundamentals
  - [2.1.1 Addressing](#2-1-1-addressing) - p. 28
```

**Incorrect**

```md
## Table of Contents

- Network Layer ........ 27
```

## 13.3.1 Source-derived index entry

**Correct**

```md
## Index

- Software interfaces
  - designing, [222](#page-222)-[228](#page-228)
  - documentation, [228](#page-228)-[229](#page-229)
```

**Incorrect**

```md
## Index

Software interfaces
    designing, [222](#page-222)-[228](#page-228)
    documentation, [228](#page-228)-[229](#page-229)

**Left column**
Activity diagrams for traces, [342](#page-342)-[343](#page-343)<br>
Actors<br>
&nbsp;&nbsp;&nbsp;&nbsp;attack, [174](#page-174)<br>
```

## 13.3.2 Final-book skeleton content boundary

**Correct for P1-P8 work Markdown**

```md
<a id="semantic-navigation"></a>
# Semantic Navigation

<a id="table-of-contents"></a>
## Table of Contents

- [Chapter 1](#chapter-1) - PDF page 1

<!-- content start -->
<a id="pdf-page-1"></a>
<!-- PDF page 1 -->
<a id="chapter-1"></a>
# Chapter 1

Source-book prose begins here.
<!-- content end -->
```

**Correct for P9 public product Markdown**

```md
---
title: "Example Book"
description: >-
  Source-grounded semantic description of the book's actual subject matter,
  major knowledge areas, distinguishing scope, and practical relevance.
topics:
  - "example core topic"
  - "example supporting concept"
  - "example method or technology"
use_when:
  - "The user needs knowledge about the book's principal subject."
  - "The user is investigating a problem materially covered by the source."
not_for:
  - "The user needs a neighboring subject explicitly outside the book's scope."
---
<!-- content start -->
<a id="pdf-page-i"></a>
<!-- PDF page i -->
![Cover](<./assets/images/cover.png>)

<a id="contents"></a>
## Contents

- [Chapter 1](#chapter-1)

<a id="pdf-page-1"></a>
<!-- PDF page 1 -->
<a id="chapter-1"></a>
# Chapter 1

Source-book prose begins here.
<!-- content end -->

## Index

- Example, [1](#pdf-page-1)

## Object Index
```

**Incorrect**

```md
# Contents

<a id="chapter-1"></a>
# Chapter 1
```

The source-book body is bounded by inert comments, not by a synthetic heading. In P9, visible semantic-navigation and reconstruction-control sections must be hidden in valid HTML comments or removed from the public Markdown.

## 13.4 Table with un-merged cells

**Correct**

```md
Table G-01. Sample results.

| Test | Condition | Value |
|---|---|---|
| A | Dry | 12 |
| A | Wet | 15 |
```

**Incorrect**

```html
<table>
  <tr><td rowspan="2">A</td><td>Dry</td><td>12</td></tr>
  <tr><td>Wet</td><td>15</td></tr>
</table>
```

unless `allow_html_tables: true` and Markdown would materially distort the table.

## 13.5 Formula block

**Correct**

```md
$$
F = m a
$$
```

**Incorrect**

```md
F = m·a   # mixed literal formatting without declared standard
```

## 13.6 Glossary entry

**Correct**

```md
<a id="zero-trust"></a>
**Zero Trust**
A source-grounded definition in one to three sentences, derived from local prose rather than general knowledge.
_References:_ [Security Architecture](#security-architecture), [PDF page 42](#pdf-page-42)
```

**Incorrect**

```md
**Zero Trust**
A broad industry definition invented from general knowledge.
```

```md
## Glossary & Key Terms

| Term | Primary target | PDF page |
|---|---|---:|
| Network Layer | [section](#network-layer) | 27 |
| Addressing | [section](#addressing) | 28 |
```

## 13.7 Blocking-state artifact

**Correct**

```markdown
---
block_type: phase_blocked
phase: P2
run_status: BLOCKED
block_reason: MISSING_INPUT
next_action: ESCALATE
timestamp_utc: "{{TIMESTAMP_UTC}}"
---

# PHASE BLOCKED
## Detail
Missing extracted Markdown required for P2.
```

**Incorrect**

```markdown
I could not continue because something is missing.
Here is a partial cleaned artifact anyway.
```

## 13.8 Image reference with angle-bracketed destination

**Correct**

```md
![Figure G-01](<./images/figure-g-01.png>)
![System topology](<./work/phases/phase-01/{{BOOK_BASE}}.images.phase.01/system topology (final).png>)
```

**Incorrect**

```md
![Figure G-01](./images/figure-g-01.png)
![System topology](./work/phases/phase-01/{{BOOK_BASE}}.images.phase.01/system topology (final).png)
```

The unwrapped form is non-canonical and MUST NOT be emitted, even when the path contains no spaces.

## 13.9 Multi-page fenced code block with deferred page markers

**Correct**

````md
```python
def build():
    step_one()
    step_two()
    return "ok"
```
<!-- PDF page 42 -->
<!-- PDF page 43 -->
````

**Incorrect**

````md
```python
def build():
    step_one()
<!-- PDF page 42 -->
    step_two()
    return "ok"
```
<!-- PDF page 43 -->
````

Deferred page markers keep the transcribed code literal and uncontaminated.

## 13.10 Multi-page formula with deferred page markers

**Correct**

````md
$$
f(x) = a x^2 + b x + c
$$
<!-- PDF page 88 -->
````

**Incorrect**

````md
$$
f(x) = a x^2
<!-- PDF page 88 -->
+ b x + c
$$
````

Deferred page markers keep the reconstructed formula mathematically intact.

## 13.11 External diagram package reference

**Correct**

```md
![{{DIAGRAM_CAPTION}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.png>)
_Diagram model:_ [YAML](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.yaml>)
_Diagram code:_ [{{NOTATION_LABEL}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.{{CODE_EXTENSION}}>)
```

**Incorrect**

````md
```mermaid
flowchart LR
  A --> B
```
````

Semantic diagram delivery uses external artifacts embedded and linked from Markdown, not inline diagram code or YAML blocks. PNG-only visual assets and diagrams use Markdown image links only and must not include YAML/code links. P10 validates the final product package without reopening semantic diagram reconstruction.
