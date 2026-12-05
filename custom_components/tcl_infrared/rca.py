"""RCA infrared protocol and TCL TV codes.

infrared-protocols has no RCA protocol and no TCL TV codes yet, so they live here.
"""

from enum import IntEnum, unique
from typing import override

from infrared_protocols.commands import Command

LEADER = (4000, -4000)
BIT_MARK = 500
ZERO_SPACE = -1000
ONE_SPACE = -2000
STOP = (500,)

TCL_ADDRESS = 0xF
# TCL sends RCA frames on a 38 kHz carrier, not the 56 kHz of standard RCA.
TCL_MODULATION_HZ = 38000


class RCACommand(Command):
    """RCA command with a 4-bit address and an 8-bit command.

    A frame is a leader, the address and command bits (MSB first), the same
    12 bits inverted, and a stop mark.
    """

    def __init__(self, *, address: int, command: int, modulation: int) -> None:
        """Initialize the RCA command."""
        super().__init__(modulation=modulation)
        self.address = address
        self.command = command

    @override
    def get_raw_timings(self) -> list[int]:
        """Get raw timings for the RCA command."""
        word = (self.address << 8) | self.command
        bits = [(word >> shift) & 1 for shift in range(11, -1, -1)]
        timings: list[int] = [*LEADER]
        for bit in bits + [1 - bit for bit in bits]:
            timings += [BIT_MARK, ONE_SPACE if bit else ZERO_SPACE]
        timings += STOP
        return timings


@unique
class TCLTVCode(IntEnum):
    """TCL TV command codes."""

    POWER = 0x2A
    VOLUME_UP = 0x2F
    VOLUME_DOWN = 0x2E
    MUTE = 0x3F
    CHANNEL_UP = 0x2D
    CHANNEL_DOWN = 0x2C
    NUM_0 = 0x30
    NUM_1 = 0x31
    NUM_2 = 0x32
    NUM_3 = 0x33
    NUM_4 = 0x34
    NUM_5 = 0x35
    NUM_6 = 0x36
    NUM_7 = 0x37
    NUM_8 = 0x38
    NUM_9 = 0x39
    NAV_UP = 0x59
    NAV_DOWN = 0x58
    # A Google TV remote capture swaps Left and Right compared to older JP1 decodes.
    NAV_LEFT = 0x57
    NAV_RIGHT = 0x56
    OK = 0xF4
    BACK = 0x27
    EXIT = 0x06
    HOME = 0x08
    MENU = 0xEC
    SETTINGS = 0xCF
    INFO = 0x3C
    INPUT = 0xA3
    TV = 0x1A
    NUMBER_PAD = 0xCD
    ASSISTANT = 0x5C
    LIVE_TV = 0xC7
    SHORTCUT = 0xC2
    NETFLIX = 0xEF
    PRIME_VIDEO = 0xC1
    YOUTUBE = 0xE2
    TCL_CHANNEL = 0xE3
    BRIGHTNESS_UP = 0x94
    BRIGHTNESS_DOWN = 0x91
    PICTURE_SETTINGS = 0x95
    # Media key candidates. Two forum sources disagree on them, and no
    # capture confirms them yet.
    PLAY_PAUSE_E8 = 0xE8
    STOP_E4 = 0xE4
    FAST_FORWARD_D8 = 0xD8
    REWIND_00 = 0x00
    PLAY_15 = 0x15
    STOP_1F = 0x1F
    FAST_FORWARD_1C = 0x1C
    REWIND_1D = 0x1D

    def to_command(self) -> RCACommand:
        """Build the RCA command for this code."""
        return RCACommand(
            address=TCL_ADDRESS, command=self.value, modulation=TCL_MODULATION_HZ
        )
