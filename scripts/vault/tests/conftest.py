import sys
from pathlib import Path

# Scripts are run as files (python3 scripts/vault/lint.py), so they import each
# other as top-level modules. Mirror that for the tests.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
