#!/bin/bash
# Builds or verifies runtime/master-prompt.md from the canonical module list.

set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
readonly SCRIPT_DIR
PROJECT_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd -P)"
readonly PROJECT_ROOT
OUTPUT_PATH="${PROJECT_ROOT}/runtime/master-prompt.md"
readonly OUTPUT_PATH
VERSION_PATH="${PROJECT_ROOT}/VERSION"
readonly VERSION_PATH
VERSION_SYNC="${PROJECT_ROOT}/build/sync-project-version.py"
readonly VERSION_SYNC
PROJECT_VERSION=""

readonly -a SOURCE_FILES=(
  "modules/00-operational-quick-reference.md"
  "modules/10-system-charter.md"
  "modules/20-trust-and-runtime-contract.md"
  "modules/30-capabilities-state-and-preflight.md"
  "modules/40-phase-capability-matrix.md"
  "modules/50-change-control-policy.md"
  "modules/60-parser-selection-grounding-edge-cases.md"
  "modules/70-markdown-dialect-and-deterministic-rules.md"
  "modules/72-final-book-markdown-skeleton.md"
  "modules/75-diagram-representation-protocol.md"
  "phases/phase-01-inspection-and-extraction.md"
  "phases/phase-02-cleanup-and-normalization.md"
  "phases/phase-03-local-semantic-repair.md"
  "phases/phase-04-scientific-and-structural-stabilization.md"
  "phases/phase-05-diagram-capture-boundary-and-evidence-lock.md"
  "phases/phase-06-diagram-semantic-and-code-reconstruction.md"
  "phases/phase-07-navigation-reconstruction.md"
  "phases/phase-08-retrieval-validation.md"
  "phases/phase-09-final-qa-and-delivery.md"
  "phases/phase-10-final-cleanup.md"
  "execution-ledgers/P01-detailed-tasks.md"
  "execution-ledgers/P02-detailed-tasks.md"
  "execution-ledgers/P03-detailed-tasks.md"
  "execution-ledgers/P04-detailed-tasks.md"
  "execution-ledgers/P05-detailed-tasks.md"
  "execution-ledgers/P06-detailed-tasks.md"
  "execution-ledgers/P07-detailed-tasks.md"
  "execution-ledgers/P08-detailed-tasks.md"
  "execution-ledgers/P09-detailed-tasks.md"
  "execution-ledgers/P10-detailed-tasks.md"
  "modules/80-validation-and-metrics.md"
  "modules/90-reporting-handoff-and-manifests.md"
  "modules/99-canonical-patterns.md"
  "appendices/appendix-a-external-preprocessing-reference.md"
  "appendices/appendix-b-standards-cross-reference.md"
)

temp_file=""

usage() {
  cat <<'USAGE'
Usage: build-master-prompt.sh --check|--write|--print

Builds runtime/master-prompt.md from the canonical module list.

Options:
  --check     Verify generated output exactly matches runtime/master-prompt.md.
  --write     Atomically rebuild runtime/master-prompt.md.
  --print     Write generated master prompt to stdout.
  -h, --help  Show this help.

Successful --check and --write runs print the generated SHA-256 digest.
USAGE
}

abort() {
  printf 'Error: %s\n' "$1" >&2
  exit "${2:-1}"
}

cleanup() {
  if [[ -n "${temp_file}" && -e "${temp_file}" ]]; then
    rm -f -- "${temp_file}"
  fi
}

require_commands() {
  local command_name
  local missing=0

  for command_name in "$@"; do
    if ! command -v "${command_name}" >/dev/null 2>&1; then
      printf 'Error: required command not found: %s\n' "${command_name}" >&2
      missing=1
    fi
  done

  if ((missing)); then
    exit 2
  fi
}

load_project_version() {
  [[ -f "${VERSION_PATH}" ]] || abort "missing root VERSION file" 3
  PROJECT_VERSION="$(tr -d '\r\n' < "${VERSION_PATH}")"
  [[ "${PROJECT_VERSION}" =~ ^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?(\+[0-9A-Za-z.-]+)?$ ]] \
    || abort "VERSION is not valid SemVer: ${PROJECT_VERSION}" 3
}

validate_sources() {
  local rel_path

  for rel_path in "${SOURCE_FILES[@]}"; do
    [[ -f "${PROJECT_ROOT}/${rel_path}" ]] \
      || abort "missing source file: ${rel_path}" 3
  done

  [[ -d "${PROJECT_ROOT}/runtime" ]] \
    || abort "missing output directory: runtime" 3
  [[ -x "${VERSION_SYNC}" ]] \
    || abort "missing executable version synchronizer: build/sync-project-version.py" 3
}

generate_master_prompt() {
  local first=1
  local rel_path

  for rel_path in "${SOURCE_FILES[@]}"; do
    if ((first == 0)); then
      printf '\n\n'
    fi
    first=0
    sed "s/@@PROJECT_VERSION@@/${PROJECT_VERSION}/g" -- "${PROJECT_ROOT}/${rel_path}"
  done
}

sha256_file() {
  local digest

  digest="$(sha256sum -- "$1")"
  printf '%s\n' "${digest%% *}"
}

prepare_temp_file() {
  temp_file="$(mktemp "${PROJECT_ROOT}/runtime/.master-prompt.XXXXXX")"
  generate_master_prompt >"${temp_file}"

  if [[ -e "${OUTPUT_PATH}" ]]; then
    chmod --reference="${OUTPUT_PATH}" "${temp_file}"
  else
    chmod 0644 "${temp_file}"
  fi
}

check_master_prompt() {
  local generated_hash

  prepare_temp_file
  generated_hash="$(sha256_file "${temp_file}")"

  if cmp -s -- "${temp_file}" "${OUTPUT_PATH}"; then
    printf 'OK: runtime/master-prompt.md matches canonical sources.\n'
    printf 'SHA-256: %s\n' "${generated_hash}"
    return 0
  fi

  printf 'Error: runtime/master-prompt.md differs from canonical sources.\n' >&2
  printf 'Generated SHA-256: %s\n' "${generated_hash}" >&2
  if [[ -e "${OUTPUT_PATH}" ]]; then
    printf 'Current SHA-256:   %s\n' "$(sha256_file "${OUTPUT_PATH}")" >&2
  fi
  return 1
}

write_master_prompt() {
  local generated_hash

  prepare_temp_file
  generated_hash="$(sha256_file "${temp_file}")"

  if [[ -e "${OUTPUT_PATH}" ]] && cmp -s -- "${temp_file}" "${OUTPUT_PATH}"; then
    rm -f -- "${temp_file}"
    temp_file=""
    printf 'OK: runtime/master-prompt.md already current.\n'
    printf 'SHA-256: %s\n' "${generated_hash}"
    return 0
  fi

  mv -f -- "${temp_file}" "${OUTPUT_PATH}"
  temp_file=""
  printf 'OK: rebuilt runtime/master-prompt.md.\n'
  printf 'SHA-256: %s\n' "${generated_hash}"
}

main() {
  local mode

  if (($# == 0)); then
    usage
    return 0
  fi

  if (($# != 1)); then
    usage >&2
    return 3
  fi

  mode="$1"
  case "${mode}" in
    -h | --help)
      usage
      ;;
    --check)
      require_commands cat chmod cmp mktemp rm sha256sum python3 sed tr
      load_project_version
      validate_sources
      python3 "${VERSION_SYNC}" --check
      check_master_prompt
      ;;
    --write)
      require_commands cat chmod cmp mktemp mv rm sha256sum python3 sed tr
      load_project_version
      validate_sources
      python3 "${VERSION_SYNC}" --write
      write_master_prompt
      ;;
    --print)
      require_commands cat sed tr
      load_project_version
      validate_sources
      generate_master_prompt
      ;;
    *)
      usage >&2
      return 3
      ;;
  esac
}

trap cleanup EXIT
main "$@"
