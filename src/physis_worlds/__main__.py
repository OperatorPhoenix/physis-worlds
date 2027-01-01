"""CLI entrypoint for ``python -m physis_worlds self-check`` and ``physis-worlds``."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Optional, Sequence

from .certificates import certify_world_suite_all


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="physis-worlds",
        description="PHYSIS open zero-proprietary blind physical worlds & W1-W10 verifier.",
    )
    parser.add_argument(
        "command",
        nargs="?",
        default="self-check",
        choices=("self-check",),
        help="Run all W1-W10 blind-world Semantic C14 v3 certificates (default: self-check).",
    )
    parser.parse_args(list(sys.argv[1:] if argv is None else argv))
    report = certify_world_suite_all()
    sys.stdout.write(json.dumps(report, indent=2, sort_keys=True) + "\n")
    return 0 if report["all_certified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
