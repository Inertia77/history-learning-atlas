#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
echo "Preview: http://localhost:8000"
python3 -m http.server 8000 --directory docs
