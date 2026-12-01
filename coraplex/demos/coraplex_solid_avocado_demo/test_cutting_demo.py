#!/usr/bin/env python
"""
Runs the avocado cutting demo headless, as CI does; a failure exits non-zero with its
traceback.
"""

from __future__ import annotations

from demos.cutting_demo import AvocadoCuttingDemonstration

if __name__ == "__main__":
    AvocadoCuttingDemonstration(headless=True).run()
