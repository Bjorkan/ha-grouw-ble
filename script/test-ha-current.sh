#!/usr/bin/env bash
# Run the official Home Assistant fixture suite without disturbing the locked dev venv.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."
pygrouw_requirement="$(uv run --no-project --python 3.14 python - <<'PY'
import json
from pathlib import Path

manifest = Path("custom_components/grouw_ble_mower/manifest.json")
requirements = json.loads(manifest.read_text(encoding="utf-8"))["requirements"]
print(next(item for item in requirements if item.startswith("pygrouw==")))
PY
)"

# The official fixtures integrate respx themselves. Do not autoload its separate plugin.
uv run --no-project --isolated --python 3.14 \
  --with-requirements requirements-ha.txt \
  --with "$pygrouw_requirement" --no-build-package pygrouw \
  pytest -q -p no:cacheprovider -p no:respx \
  -o asyncio_default_fixture_loop_scope=function
