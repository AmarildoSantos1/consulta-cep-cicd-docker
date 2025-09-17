# tests/conftest.py
# Garante que a raiz do repo entra no sys.path (GitLab CI e local)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # <repo-root>
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
