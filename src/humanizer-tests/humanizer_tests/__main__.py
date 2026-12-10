"""Запуск всех локальных проверок humanizer-ru одной командой."""

from __future__ import annotations

import subprocess
import sys

MODULES = (
    "test_markers",
    "test_score",
    "test_scan",
    "test_facts_numbers",
)


def main() -> int:
    for name in MODULES:
        print(f"=== {name} ===", flush=True)
        result = subprocess.run([sys.executable, "-m", f"humanizer_tests.{name}"])
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
