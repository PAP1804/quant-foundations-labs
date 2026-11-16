#!/usr/bin/env python3
"""No-keys smoke test for the TradingAgents install.

Verifies, without any API key and without calling any LLM:
  1. `tradingagents` imports and reports its version.
  2. The core graph class (`TradingAgentsGraph`) imports.
  3. The `tradingagents` CLI entry point exists and `--help` exits 0.

Exit 0 on success, 1 on any failure. Run from anywhere:

    python smoke_test.py

The TradingAgents venv must be the active interpreter (e.g. the venv created
per examples/tradingagents/README.md). No network calls to an LLM are made.
"""

import os
import shutil
import subprocess
import sys


def check_imports() -> str:
    import tradingagents  # noqa: F401  (imported for the version check)
    from tradingagents import __version__
    from tradingagents.graph.trading_graph import TradingAgentsGraph  # noqa: F401
    from tradingagents import default_config  # noqa: F401

    return __version__


def check_cli() -> None:
    cli = shutil.which("tradingagents")
    if cli is None:
        # Not activated, but the venv interpreter implies its own bin dir.
        candidate = os.path.join(os.path.dirname(sys.executable), "tradingagents")
        cli = candidate if os.path.isfile(candidate) else None
    if cli is None:
        raise RuntimeError("`tradingagents` CLI not on PATH (activate the venv first)")
    proc = subprocess.run(
        [cli, "--help"], capture_output=True, text=True, timeout=120
    )
    if proc.returncode != 0:
        raise RuntimeError(f"`tradingagents --help` exited {proc.returncode}")
    for flag in ("--ticker", "--date", "--analysts"):
        if flag not in proc.stdout:
            raise RuntimeError(f"`tradingagents --help` is missing {flag}")


def main() -> int:
    try:
        version = check_imports()
    except Exception as exc:  # noqa: BLE001 - report and exit 1
        print(f"FAIL: tradingagents import: {exc}")
        return 1
    print(f"OK: tradingagents imports, version {version}")

    try:
        check_cli()
    except Exception as exc:  # noqa: BLE001 - report and exit 1
        print(f"FAIL: tradingagents CLI: {exc}")
        return 1
    print("OK: `tradingagents --help` exits 0 (--ticker / --date / --analysts present)")

    print("Smoke test passed — no API keys used, no LLM called.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
