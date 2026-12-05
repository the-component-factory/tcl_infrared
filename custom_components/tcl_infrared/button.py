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
        key="next_53", translation_key="next_53", code=TCLTVCode.NEXT_53
    ),
    TclInfraredButtonEntityDescription(
        key="previous_ba", translation_key="previous_ba", code=TCLTVCode.PREVIOUS_BA
    ),
    TclInfraredButtonEntityDescription(
        key="red_00", translation_key="red_00", code=TCLTVCode.RED_00
    ),
    TclInfraredButtonEntityDescription(
        key="green_e8", translation_key="green_e8", code=TCLTVCode.GREEN_E8
    ),
    TclInfraredButtonEntityDescription(
        key="yellow_e4", translation_key="yellow_e4", code=TCLTVCode.YELLOW_E4
    ),
    TclInfraredButtonEntityDescription(
        key="blue_d8", translation_key="blue_d8", code=TCLTVCode.BLUE_D8
    ),
    TclInfraredButtonEntityDescription(
        key="subtitle_80", translation_key="subtitle_80", code=TCLTVCode.SUBTITLE_80
    ),
    TclInfraredButtonEntityDescription(
        key="language_df", translation_key="language_df", code=TCLTVCode.LANGUAGE_DF
    ),
    TclInfraredButtonEntityDescription(
        key="text_1e", translation_key="text_1e", code=TCLTVCode.TEXT_1E
    ),
    TclInfraredButtonEntityDescription(
        key="list_61", translation_key="list_61", code=TCLTVCode.LIST_61
    ),
    TclInfraredButtonEntityDescription(
        key="favorite_05", translation_key="favorite_05", code=TCLTVCode.FAVORITE_05
    ),
    TclInfraredButtonEntityDescription(
        key="record_17", translation_key="record_17", code=TCLTVCode.RECORD_17
    ),
    TclInfraredButtonEntityDescription(
        key="sleep_07", translation_key="sleep_07", code=TCLTVCode.SLEEP_07
    ),
    TclInfraredButtonEntityDescription(
        key="eco_f0", translation_key="eco_f0", code=TCLTVCode.ECO_F0
    ),
    TclInfraredButtonEntityDescription(
        key="usb_02", translation_key="usb_02", code=TCLTVCode.USB_02
    ),
    TclInfraredButtonEntityDescription(
        key="smart_tv_ea", translation_key="smart_tv_ea", code=TCLTVCode.SMART_TV_EA
    ),
    TclInfraredButtonEntityDescription(
        key="tv_3a", translation_key="tv_3a", code=TCLTVCode.TV_3A
    ),
    TclInfraredButtonEntityDescription(
        key="three_d_98", translation_key="three_d_98", code=TCLTVCode.THREE_D_98
    ),
    TclInfraredButtonEntityDescription(
        key="picture_mode_12",
        translation_key="picture_mode_12",
        code=TCLTVCode.PICTURE_MODE_12,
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
