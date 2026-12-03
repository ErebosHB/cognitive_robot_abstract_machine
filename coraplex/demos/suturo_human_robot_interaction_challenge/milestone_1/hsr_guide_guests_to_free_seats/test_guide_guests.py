#!/usr/bin/env python
"""
The check CI runs on the guest guiding demo.
"""

from __future__ import annotations

import traceback


def main() -> None:
    """
    Run the demo in MuJoCo without a viewer and with a person on the right seat place,
    and exit non-zero with a traceback on failure, unless one guest was guided to the
    left seat place and the sofa is full afterwards.
    """
    try:
        from coraplex.guest_guiding import GuestGuidingDemonstration
        from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat

        demonstration = GuestGuidingDemonstration(
            occupied_seats=[SofaSeat.RIGHT], headless=True
        )
        world = demonstration.run()
        print(demonstration.report.to_text(), flush=True)
        guided_seats = [seating.seat for seating in demonstration.report.seatings]
        if guided_seats != [SofaSeat.LEFT]:
            raise AssertionError(f"Expected one guest on LEFT, got {guided_seats}")
        free_seats = SofaSeat.free_in(world)
        if free_seats:
            raise AssertionError(f"Expected a full sofa, got {free_seats} free")
    except Exception:
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    main()
