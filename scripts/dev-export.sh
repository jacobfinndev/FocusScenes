#!/usr/bin/env bash
set -euo pipefail
FILE=${1:-scenes.json}
python3 - <<'PY'
from focus_scenes.storage import Storage
from pathlib import Path
import json
scenes = Storage(Path('dev-scenes.json')).load() if Path('dev-scenes.json').exists() else Storage().load()
print(json.dumps([{'title': s.title, 'items': s.items, 'done': s.done} for s in scenes], indent=2))
PY
