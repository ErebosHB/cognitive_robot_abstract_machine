#!/usr/bin/env python
"""
Runs the avocado skin peeling demo headless, as CI does; a failure exits non-zero with
its traceback.
"""

from __future__ import annotations

from demos.skin_peeling_demo import SkinPeelingDemonstration

if __name__ == "__main__":
    SkinPeelingDemonstration(headless=True).run()
