#!/usr/bin/env python
"""
Runs the demo of Tracy halving the avocado headless; a failure exits non-zero with its
traceback.
"""

from __future__ import annotations

from demos.tracy_cutting_demo import TracyCuttingDemonstration

if __name__ == "__main__":
    TracyCuttingDemonstration(headless=True).run()
