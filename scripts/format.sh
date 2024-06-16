#!/usr/bin/env bash
set -euo pipefail
fd -e py | xargs -I{} python3 -m pyflakes {} || true

