"""Tests for the RCA protocol and the TCL TV codes."""

import pytest

from custom_components.tcl_infrared.rca import TCLTVCode

# First frame of Pronto captures of a TCL remote, from the leader to the stop mark.
PRONTO_FRAMES = {
    TCLTVCode.MUTE: (
        "0098 009B 0012 004D 0012 004D 0012 004D 0012 004D 0013 0027 0013 0027 "
        "0013 004C 0013 004C 0013 004C 0013 004C 0013 004C 0013 004C 0013 0027 "
        "0013 0027 0013 0027 0013 0027 0013 004C 0013 004C 0013 0027 0013 0027 "
        "0013 0027 0013 0027 0013 0027 0013 0027 0013"
    ),
    TCLTVCode.POWER: (
        "0098 009B 0012 004D 0012 004D 0012 004D 0012 004D 0013 0027 0012 0028 "
        "0013 004C 0013 0027 0013 004C 0013 0027 0013 004C 0013 0027 0013 0027 "
        "0013 0027 0013 0027 0013 0027 0013 004C 0013 004C 0013 0027 0013 004C "
        "0013 0027 0013 004C 0013 0027 0013 004C 0013"
    ),
    TCLTVCode.INPUT: (
        "0098 009B 0012 004D 0012 004D 0012 004D 0012 004D 0013 004C 0012 0028 "
        "0013 004C 0013 0027 0013 0027 0013 0027 0013 004C 0013 004C 0013 0027 "
        "0013 0027 0013 0027 0013 0027 0013 0027 0013 004C 0013 0027 0013 004C "
        "0013 004C 0013 004C 0013 0027 0013 0027 0013"
    ),
    TCLTVCode.MENU: (
        "0098 009B 0012 004D 0012 004D 0012 004D 0012 004D 0013 004C 0013 004C "
        "0013 004C 0013 0027 0013 004C 0013 004C 0013 0027 0013 0027 0013 0027 "
        "0013 0027 0013 0027 0013 0027 0013 0027 0013 0027 0013 0027 0013 004C "
        "0013 0027 0013 0027 0013 004C 0013 004C 0013"
    ),
}
# Pronto frequency word 0x006D: 109 periods of 0.241246 µs each.
PRONTO_UNIT_US = 0x6D * 0.241246


@pytest.mark.parametrize("code", list(PRONTO_FRAMES))
def test_matches_capture(code: TCLTVCode) -> None:
    """Test the encoded frame matches a capture of a TCL remote."""
    captured = [int(word, 16) * PRONTO_UNIT_US for word in PRONTO_FRAMES[code].split()]

    command = code.to_command()
    timings = command.get_raw_timings()

    assert command.modulation == 38000
    assert len(timings) == len(captured) == 51
    for timing, expected in zip(timings, captured, strict=True):
        assert abs(abs(timing) - expected) <= expected * 0.25
    assert all(timing > 0 for timing in timings[::2])
    assert all(timing < 0 for timing in timings[1::2])
