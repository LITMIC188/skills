"""兼容 SKILL.md 中 `${CLAUDE_PLUGIN_ROOT}/python\\claims_analyzer.py` 路径的入口模块。"""

from __future__ import annotations

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from mcp_server.claims_analyzer import ClaimsAnalyzer, main

__all__ = ["ClaimsAnalyzer", "main"]

if __name__ == "__main__":
    main()
