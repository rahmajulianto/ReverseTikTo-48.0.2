"""CLI entry point: python -m reversetok48 [url] [--sign-only]."""

import sys

from src.client import main

if __name__ == "__main__":
    sys.exit(main())