#!/usr/bin/env python
"""
Runs the avocado slicing demo headless, as CI does; a failure exits non-zero with its
traceback.
"""

from __future__ import annotations

from slicing_demo import AvocadoSlicingDemonstration

if __name__ == "__main__":
    AvocadoSlicingDemonstration(headless=True).run()
