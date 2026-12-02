#!/usr/bin/env bash
# Direct HTTP requests using an OAuth token; no secrets in source control.
set -euo pipefail
HOST="${1:?Provide workspace origin}"
TOKEN=$(databricks auth token --profile training | python3 -c 'import json,sys; print(json.load(sys.stdin)["access_token"])')
trap 'unset TOKEN' EXIT
for endpoint in /api/2.0/preview/scim/v2/Me /api/2.1/unity-catalog/catalogs /api/2.0/sql/warehouses; do
  printf '\n%s\n' "$endpoint"
  # Read authorization header through stdin to avoid exposing token in curl arguments.
  printf 'Authorization: Bearer %s\n' "$TOKEN" | curl --fail --silent --show-error -H @- "${HOST%/}${endpoint}"
  printf '\n'
done
