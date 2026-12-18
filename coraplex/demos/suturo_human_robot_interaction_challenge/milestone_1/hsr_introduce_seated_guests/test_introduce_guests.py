#!/usr/bin/env python
"""
The check CI runs on the guest introduction demo.
"""

from __future__ import annotations

import traceback


def main() -> None:
    """
    Run the guest guiding with scripted guests in MuJoCo on an empty sofa without a
    viewer, a voice or a camera window, and exit non-zero with a traceback on failure,
    unless both scripted guests were welcomed and seated.
    """
    try:
        from coraplex.guest_guiding.demonstration import GuestGuidingDemonstration
        from coraplex.guest_guiding.introductions import ScriptedHost
        from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat

        host = ScriptedHost()
        demonstration = GuestGuidingDemonstration(host=host, headless=True)
        world = demonstration.run()
        print(demonstration.report.to_text(), flush=True)
        if host.guests != host.arriving_guests:
            raise AssertionError(
                f"Expected {host.arriving_guests} welcomed, got {host.guests}"
            )
        free_seats = SofaSeat.free_in(world)
        if free_seats:
            raise AssertionError(f"Expected a full sofa, got {free_seats} free")
    except Exception:
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    main()
