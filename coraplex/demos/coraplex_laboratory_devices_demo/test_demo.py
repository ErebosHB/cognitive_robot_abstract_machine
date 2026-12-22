#!/usr/bin/env python
"""
Simulates every laboratory device of the demo for a moment without a viewer, as CI does;
a failure exits non-zero with its traceback.
"""

from __future__ import annotations

from demo import main

if __name__ == "__main__":
    main(headless=True)
