# Versioning Policy

## Canonical version

This repository has exactly one project release version. Its single source of truth is the root [`VERSION`](../VERSION) file.

The development line uses Semantic Versioning in major version `0`. `0.x` communicates that the public API and contracts are still unstable. A `-dev` pre-release identifier communicates that the repository is under active development and is not a stable release. Read the exact current value from `VERSION`.

## Git tags

The canonical project version stored in files and machine-readable contracts does not include a `v` prefix. A Git tag may use the conventional prefix:

```text
v<VERSION>
```

The tag prefix is repository naming syntax; it is not a second version value.

## Unified contract field

Machine-readable artifacts that need to identify the project release use only:

```yaml
project_version: "<exact value from VERSION>"
```

The following legacy concepts are not independent release axes and must not be reintroduced:

- prompt version;
- schema version;
- reconstruction version.

Runtime prompts, JSON Schemas, manifests, reports, diagram models, inventories, examples, and generated product metadata all belong to the same project release and therefore use the same `project_version` when a version field is required.

## Schema evolution during development

JSON Schema shape changes are part of the project release itself. Schemas do not maintain an independent release number. While the project remains in `0.x`, breaking contract changes are permitted when documented and synchronized with the project version.

If the project later requires simultaneous support for multiple incompatible public contract generations, that compatibility policy must be designed explicitly before introducing any additional protocol or format version identifier.

## Source of truth and synchronization

Change the version only in `VERSION`, then run:

```bash
bash build/build-master-prompt.sh --write
bash build/build-master-prompt.sh --check
```

The build invokes `build/sync-project-version.py`, which synchronizes and verifies exact `project_version` declarations in schemas and checked-in examples. The runtime prompt is generated from canonical sources with the current `VERSION` injected at build time.

A release/version check must fail when:

- a schema or checked-in versioned example declares a different `project_version`;
- a legacy `prompt_version`, `schema_version`, or `reconstruction_version` field returns to an operational project surface;
- a build-time project-version token leaks into a non-generated public document;
- `runtime/master-prompt.md` does not match the canonical sources compiled with the root `VERSION` value.

## Release progression

An illustrative initial-development progression is:

```text
0.x.y-dev
0.x.y-alpha.1   # optional public alpha milestone
0.x.y-beta.1    # optional beta milestone
0.x.y-rc.1      # optional release candidate
0.x.y           # non-prerelease 0.x milestone
```

A future `1.0.0` signals the first stable public contract. Until then, consumers must treat interfaces and schemas as development-stage contracts.
