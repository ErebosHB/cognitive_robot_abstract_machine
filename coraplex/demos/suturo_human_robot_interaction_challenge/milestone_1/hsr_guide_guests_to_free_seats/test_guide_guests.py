#!/usr/bin/env python
"""
The check CI runs on the guest guiding demo.
"""

from __future__ import annotations

import traceback


def main() -> None:
    """
    Run the demo in MuJoCo without a viewer and with a person on the right seat place,
    and exit non-zero with a traceback on failure, unless the first scripted guest was
    welcomed and guided to the left seat place and the sofa is full afterwards.
    """
    try:
        from coraplex.guest_guiding.demonstration import GuestGuidingDemonstration
        from coraplex.guest_guiding.introductions import ScriptedHost
        from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat

        host = ScriptedHost()
        demonstration = GuestGuidingDemonstration(
            occupied_seats=[SofaSeat.RIGHT], host=host, headless=True
        )
        world = demonstration.run()
        print(demonstration.report.to_text(), flush=True)
        if host.guests != host.arriving_guests[:1]:
            raise AssertionError(
                f"Expected {host.arriving_guests[:1]} welcomed, got {host.guests}"
            )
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
