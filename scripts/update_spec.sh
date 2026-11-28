#!/usr/bin/env bash
# Pull the published OpenAPI spec and regenerate the models from it.
set -euo pipefail

SPEC_URL="${HABITERRE_SPEC_URL:-https://developers.habiterre.com/openapi.json}"
cd "$(dirname "$0")/.."

curl --fail --silent --show-error "$SPEC_URL" -o spec/openapi.json
./scripts/generate_models.sh
