# Visual Asset Policy Manual Checks

These checks verify the `visual_asset_policy` + `diagram_policy.processing_mode` refactor.

## Case A: photograph

Input concept:

```text
Figure 1: author photograph
```

Expected:

```text
visual_class: photograph
semantic_processing_eligible: false
PNG extracted when visual_asset_policy allows it
Markdown image link exists when markdown_embedding is embedded_png_link
No observations.yaml
No semantic YAML
No diagram code
No YAML/code links
```

## Case B: diagram in `png_only`

Manifest:

```yaml
diagram_policy:
  processing_mode: png_only
```

Expected:

```text
visual_class: diagram
PNG extracted
Markdown image link exists
semantic_model_yaml_status: disabled_by_manifest
diagram_code_status: disabled_by_manifest
No observations.yaml
No semantic YAML
No diagram code
```

## Case C: diagram in `semantic_and_code`

Manifest:

```yaml
diagram_policy:
  processing_mode: semantic_and_code
```

Expected:

```text
visual_class: diagram
P5 capture lock exists
observations.yaml exists
semantic YAML exists
diagram code exists
Markdown PNG/YAML/code links exist
```

## Case D: unknown object

Expected:

```text
visual_class: unknown
semantic_processing_eligible: false
PNG-only or preserve-reference depending on visual_asset_policy
No semantic YAML
No diagram code
```

## Case E: violation blocking

If a photo generates YAML/code:

```text
non_diagram_semantic_reconstruction_violation_count > 0
run blocks
```

If PNG-only generates YAML/code:

```text
png_only_yaml_code_violation_count > 0
run blocks
```
