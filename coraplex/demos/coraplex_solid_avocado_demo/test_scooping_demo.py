#!/usr/bin/env python
"""
Runs the avocado scooping demo headless, as CI does; a failure exits non-zero with its
traceback.
"""

from __future__ import annotations

from demos.scooping_demo import AvocadoScoopingDemonstration

if __name__ == "__main__":
    AvocadoScoopingDemonstration(headless=True).run()
