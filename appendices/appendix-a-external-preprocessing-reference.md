# Appendix A — Auxiliary Preprocessing Reference

Use these preprocessing patterns only as optional, reviewable aids. Never apply automated text normalization across code, formulas, or tables without prior classification.

Example safe patterns:

```bash
# Dot leaders followed by a trailing page locator at end of line
s/[.]{3,}\s*(?:[ivxlcdm]+|\d+|[A-Za-z]+-\d+)\s*$//i

# Normalize irregular horizontal rules
s/^[ \t]*[-_=]{4,}[ \t]*$/---/gm
```

Do not use blanket regex that removes all bracketed numeric lines or all numeric-only lines. Classify page furniture before deleting it.
