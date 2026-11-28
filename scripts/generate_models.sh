#!/usr/bin/env bash
# Regenerate Pydantic models from the vendored public spec. CI fails if the output differs from what is committed.
set -euo pipefail
cd "$(dirname "$0")/.."

uv run --frozen datamodel-codegen \
  --input spec/openapi.json \
  --input-file-type openapi \
  --output src/habiterre_sdk/models/_generated.py \
  --output-model-type pydantic_v2.BaseModel \
  --base-class habiterre_sdk.models._base.HabiTerreModel \
  --target-python-version 3.11 \
  --use-annotated \
  --use-standard-collections \
  --use-union-operator \
  --use-specialized-enum \
  --enum-field-as-literal one \
  --field-constraints \
  --use-title-as-name \
  --collapse-root-models \
  --read-only-write-only-model-type request-response \
  --capitalise-enum-members \
  --use-double-quotes \
  --disable-timestamp \
  --formatters ruff-format \
  --custom-file-header "# Generated from spec/openapi.json by scripts/generate_models.sh. Do not edit by hand."
