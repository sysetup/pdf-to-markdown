# Optional tools for the LLM agent host

> **Support status for maintainer build tooling (`0.1.0-dev`):** the canonical builder and contract CI are currently verified on Linux/Ubuntu only. macOS commands below document optional host tools for document processing; they are not a claim that `build/build-master-prompt.sh` is supported on macOS.

## System base

### Ubuntu/Debian

```bash
sudo apt-get update
sudo apt-get install -y \
  git curl wget ca-certificates build-essential pkg-config \
  python3 python3-venv python3-pip \
  nodejs npm \
  default-jre \
  jq \
  yq
```

### macOS

```bash
brew install \
  git curl wget \
  python node openjdk \
  jq yq
```

---

## 6.2 PDF inspection / extraction

Required for P1, PDF comparison, page labels, metadata, and text extraction.

```bash
# Ubuntu/Debian
sudo apt-get install -y \
  poppler-utils \
  qpdf \
  mupdf-tools \
  exiftool

# macOS
brew install poppler qpdf mupdf exiftool
```

Key tools:

| Tool         | Use                                    |
| ------------ | -------------------------------------- |
| `pdfinfo`    | metadata, pages, basic labels          |
| `pdftotext`  | text extraction                        |
| `pdftocairo` | rendering/crops                        |
| `pdfimages`  | image extraction                       |
| `qpdf`       | PDF inspection/validation              |
| `mutool`     | rendering, text extraction, inspection |
| `exiftool`   | metadata/XMP                           |

These match the tool families recommended by the prompt itself for PDF inspection, metadata, and layout.

---

## 6.3 OCR and scanned PDFs

```bash
# Ubuntu/Debian
sudo apt-get install -y \
  tesseract-ocr \
  tesseract-ocr-eng \
  tesseract-ocr-spa \
  ocrmypdf

# macOS
brew install tesseract ocrmypdf
brew install tesseract-lang
```

For bilingual English/Spanish documents:

```bash
tesseract --list-langs
```

Ideally, the following should be available:

```text
eng
spa
```

---

## 6.4 Images, crops, and visual QA

```bash
# Ubuntu/Debian
sudo apt-get install -y \
  imagemagick \
  graphicsmagick \
  libvips-tools

# macOS
brew install imagemagick graphicsmagick vips
```

Python:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install \
  pillow \
  opencv-python \
  numpy \
  scikit-image \
  pymupdf \
  pdfplumber \
  pypdf
```

Key tools:

| Tool        | Use                                      |
| ----------- | ---------------------------------------- |
| ImageMagick | crops, conversions, inspection           |
| OpenCV      | boundary detection, contamination checks |
| PyMuPDF     | programmatic PDF rendering/extraction    |
| pdfplumber  | layout/table extraction                  |
| pypdf       | metadata/page handling                   |

---

## 6.5 Markdown, links, and CommonMark/GFM

```bash
npm install -g \
  markdownlint-cli2 \
  markdown-link-check
```

Python:

```bash
pip install \
  markdown-it-py \
  linkify-it-py \
  mdit-py-plugins \
  commonmark
```

Optional:

```bash
npm install -g prettier
```

---

## 6.6 YAML, JSON, schemas, and manifests

```bash
pip install \
  pyyaml \
  ruamel.yaml \
  jsonschema \
  check-jsonschema
```

System:

```bash
jq --version
yq --version
```

Use:

| Tool          | Use                                      |
| ------------- | ---------------------------------------- |
| `jq`          | validate/query JSON manifests            |
| `yq`          | validate/query YAML                      |
| `jsonschema`  | manifest contracts                       |
| `ruamel.yaml` | more controlled YAML round-trip handling |

---

## 6.7 PNG and package QA

```bash
# Ubuntu/Debian
sudo apt-get install -y \
  imagemagick \
  pngcheck

# macOS
brew install imagemagick pngcheck
```

Python:

```bash
pip install \
  lxml \
  defusedxml \
  scour
```

Key tools:

| Tool         | Use                                    |
| ------------ | -------------------------------------- |
| `identify`   | inspect dimensions, mode, and metadata |
| `compare`    | review controlled visual differences   |
| `pngcheck`   | validate PNG integrity                 |
| `defusedxml` | secure parsing of auxiliary XML        |

---

## 6.8 Diagram code toolchain

The prompt supports `plantuml`, `structurizr`, `d2`, `mermaid`, `graphviz`, `bpmn`, `dmn`, `latex`, and `markdown_table`.

I would install:

```bash
# Ubuntu/Debian
sudo apt-get install -y graphviz plantuml

# macOS
brew install graphviz plantuml
```

Node:

```bash
npm install -g \
  @mermaid-js/mermaid-cli
```

D2:

```bash
# macOS
brew install d2

# Linux: prefer a trusted distribution/package-manager package when available.
# Otherwise, download a specific D2 release artifact and its published checksums,
# verify the checksum locally, then install the verified binary. Do not pipe a
# network installer directly into a shell.
D2_VERSION="vX.Y.Z"
# 1. Download the release archive for $D2_VERSION from the official release page.
# 2. Download the checksums file from the same release.
# 3. Verify with sha256sum (or shasum -a 256) before installing.
```

Structurizr CLI:

```bash
mkdir -p tools/structurizr
# Download the structurizr-cli release into tools/structurizr/
```

LaTeX:

```bash
# Ubuntu/Debian, reasonable option
sudo apt-get install -y \
  texlive-latex-base \
  texlive-latex-extra \
  texlive-fonts-recommended

# macOS
brew install --cask mactex-no-gui
```

BPMN/DMN:

```bash
npm install -g \
  bpmn-moddle \
  dmn-moddle
```

---

## 6.9 Security and package integrity

```bash
# Ubuntu/Debian
sudo apt-get install -y \
  ripgrep \
  fd-find \
  shellcheck

# macOS
brew install ripgrep fd shellcheck
```

Python:

```bash
pip install \
  detect-secrets \
  bandit
```

Hashing:

```bash
sha256sum --version   # Linux
shasum -a 256 file    # macOS fallback
```

## Diagram semantic YAML

Diagram reconstruction emits semantic YAML using the same `project_version` declared by the root `VERSION` file. The contract separates evidence, logical model, visual view, rendering targets, traceability, validation, and compatibility. Maintain the schema at `schemas/diagram_semantic_model.schema.json`; maintain profile metadata at `schemas/diagram_profile_registry.yaml`.
