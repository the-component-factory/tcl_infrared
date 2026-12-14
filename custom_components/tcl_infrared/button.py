"""Button platform for the TCL Infrared integration."""

from dataclasses import dataclass
from typing import override

from homeassistant.components.button import ButtonEntity, ButtonEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .entity import TclInfraredEntity
from .rca import TCLTVCode

PARALLEL_UPDATES = 1


@dataclass(frozen=True, kw_only=True)
class TclInfraredButtonEntityDescription(ButtonEntityDescription):
    """Describes a TCL TV remote button."""

    code: TCLTVCode


BUTTONS: tuple[TclInfraredButtonEntityDescription, ...] = (
    TclInfraredButtonEntityDescription(
        key="power", translation_key="power", code=TCLTVCode.POWER
    ),
    TclInfraredButtonEntityDescription(
        key="channel_up", translation_key="channel_up", code=TCLTVCode.CHANNEL_UP
    ),
    TclInfraredButtonEntityDescription(
        key="channel_down", translation_key="channel_down", code=TCLTVCode.CHANNEL_DOWN
    ),
    TclInfraredButtonEntityDescription(
        key="up", translation_key="up", code=TCLTVCode.NAV_UP
    ),
    TclInfraredButtonEntityDescription(
        key="down", translation_key="down", code=TCLTVCode.NAV_DOWN
    ),
    TclInfraredButtonEntityDescription(
        key="left", translation_key="left", code=TCLTVCode.NAV_LEFT
    ),
    TclInfraredButtonEntityDescription(
        key="right", translation_key="right", code=TCLTVCode.NAV_RIGHT
    ),
    TclInfraredButtonEntityDescription(
        key="ok", translation_key="ok", code=TCLTVCode.OK
    ),
    TclInfraredButtonEntityDescription(
        key="back", translation_key="back", code=TCLTVCode.BACK
    ),
    TclInfraredButtonEntityDescription(
        key="exit", translation_key="exit", code=TCLTVCode.EXIT
    ),
    TclInfraredButtonEntityDescription(
        key="home", translation_key="home", code=TCLTVCode.HOME
    ),
    TclInfraredButtonEntityDescription(
        key="menu", translation_key="menu", code=TCLTVCode.MENU
    ),
    TclInfraredButtonEntityDescription(
        key="settings", translation_key="settings", code=TCLTVCode.SETTINGS
    ),
    TclInfraredButtonEntityDescription(
        key="info", translation_key="info", code=TCLTVCode.INFO
    ),
    TclInfraredButtonEntityDescription(
        key="tv", translation_key="tv", code=TCLTVCode.TV
    ),
    TclInfraredButtonEntityDescription(
        key="number_pad", translation_key="number_pad", code=TCLTVCode.NUMBER_PAD
    ),
    TclInfraredButtonEntityDescription(
        key="assistant", translation_key="assistant", code=TCLTVCode.ASSISTANT
    ),
    TclInfraredButtonEntityDescription(
        key="live_tv", translation_key="live_tv", code=TCLTVCode.LIVE_TV
    ),
    TclInfraredButtonEntityDescription(
        key="shortcut", translation_key="shortcut", code=TCLTVCode.SHORTCUT
    ),
    TclInfraredButtonEntityDescription(
        key="netflix", translation_key="netflix", code=TCLTVCode.NETFLIX
    ),
    TclInfraredButtonEntityDescription(
        key="prime_video", translation_key="prime_video", code=TCLTVCode.PRIME_VIDEO
    ),
    TclInfraredButtonEntityDescription(
        key="youtube", translation_key="youtube", code=TCLTVCode.YOUTUBE
    ),
    TclInfraredButtonEntityDescription(
        key="tcl_channel", translation_key="tcl_channel", code=TCLTVCode.TCL_CHANNEL
    ),
    TclInfraredButtonEntityDescription(
        key="brightness_up",
        translation_key="brightness_up",
        code=TCLTVCode.BRIGHTNESS_UP,
    ),
    TclInfraredButtonEntityDescription(
        key="brightness_down",
        translation_key="brightness_down",
        code=TCLTVCode.BRIGHTNESS_DOWN,
    ),
    TclInfraredButtonEntityDescription(
        key="picture_settings",
        translation_key="picture_settings",
        code=TCLTVCode.PICTURE_SETTINGS,
    ),
    TclInfraredButtonEntityDescription(
        key="fast_forward",
        translation_key="fast_forward",
        code=TCLTVCode.FAST_FORWARD,
    ),
    TclInfraredButtonEntityDescription(
        key="rewind", translation_key="rewind", code=TCLTVCode.REWIND
    ),
    TclInfraredButtonEntityDescription(
        key="input", translation_key="input", code=TCLTVCode.INPUT
    ),
    TclInfraredButtonEntityDescription(
        key="num_0", translation_key="num_0", code=TCLTVCode.NUM_0
    ),
    TclInfraredButtonEntityDescription(
        key="num_1", translation_key="num_1", code=TCLTVCode.NUM_1
    ),
    TclInfraredButtonEntityDescription(
        key="num_2", translation_key="num_2", code=TCLTVCode.NUM_2
    ),
    TclInfraredButtonEntityDescription(
        key="num_3", translation_key="num_3", code=TCLTVCode.NUM_3
    ),
    TclInfraredButtonEntityDescription(
        key="num_4", translation_key="num_4", code=TCLTVCode.NUM_4
    ),
    TclInfraredButtonEntityDescription(
        key="num_5", translation_key="num_5", code=TCLTVCode.NUM_5
    ),
    TclInfraredButtonEntityDescription(
        key="num_6", translation_key="num_6", code=TCLTVCode.NUM_6
    ),
    TclInfraredButtonEntityDescription(
        key="num_7", translation_key="num_7", code=TCLTVCode.NUM_7
    ),
    TclInfraredButtonEntityDescription(
        key="num_8", translation_key="num_8", code=TCLTVCode.NUM_8
    ),
    TclInfraredButtonEntityDescription(
        key="num_9", translation_key="num_9", code=TCLTVCode.NUM_9
    ),
    TclInfraredButtonEntityDescription(
        key="red", translation_key="red", code=TCLTVCode.RED
    ),
    TclInfraredButtonEntityDescription(
        key="green", translation_key="green", code=TCLTVCode.GREEN
    ),
    TclInfraredButtonEntityDescription(
        key="yellow", translation_key="yellow", code=TCLTVCode.YELLOW
    ),
    TclInfraredButtonEntityDescription(
        key="blue", translation_key="blue", code=TCLTVCode.BLUE
    ),
    TclInfraredButtonEntityDescription(
        key="subtitle", translation_key="subtitle", code=TCLTVCode.SUBTITLE
    ),
    TclInfraredButtonEntityDescription(
        key="text", translation_key="text", code=TCLTVCode.TEXT
    ),
    TclInfraredButtonEntityDescription(
        key="list", translation_key="list", code=TCLTVCode.LIST
    ),
    TclInfraredButtonEntityDescription(
        key="usb", translation_key="usb", code=TCLTVCode.USB
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the TCL TV remote buttons."""
    async_add_entities(TclInfraredButton(entry, description) for description in BUTTONS)


class TclInfraredButton(TclInfraredEntity, ButtonEntity):
    """A TCL TV remote button."""

    entity_description: TclInfraredButtonEntityDescription

    def __init__(
        self, entry: ConfigEntry, description: TclInfraredButtonEntityDescription
    ) -> None:
        """Initialize the button."""
        super().__init__(entry, description.key)
        self.entity_description = description

    @override
    async def async_press(self) -> None:
        """Send the code of the button."""
        await self._send_code(self.entity_description.code)
