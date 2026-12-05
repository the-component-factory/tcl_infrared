"""Media player platform for the TCL Infrared integration."""

from typing import override

from homeassistant.components.media_player import (
    MediaPlayerDeviceClass,
    MediaPlayerEntity,
    MediaPlayerEntityFeature,
    MediaPlayerState,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity

from .entity import TclInfraredEntity
from .rca import TCLTVCode

PARALLEL_UPDATES = 1


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the TCL TV media player."""
    async_add_entities([TclInfraredMediaPlayer(entry)])


class TclInfraredMediaPlayer(TclInfraredEntity, MediaPlayerEntity, RestoreEntity):
    """TCL TV media player with an assumed state."""

    _attr_name = None
    _attr_assumed_state = True
    _attr_device_class = MediaPlayerDeviceClass.TV
    _attr_supported_features = (
        MediaPlayerEntityFeature.TURN_ON
        | MediaPlayerEntityFeature.TURN_OFF
        | MediaPlayerEntityFeature.VOLUME_STEP
        | MediaPlayerEntityFeature.VOLUME_MUTE
        | MediaPlayerEntityFeature.NEXT_TRACK
        | MediaPlayerEntityFeature.PREVIOUS_TRACK
    )

    def __init__(self, entry: ConfigEntry) -> None:
        """Initialize the media player."""
        super().__init__(entry, "media_player")

    @override
    async def async_added_to_hass(self) -> None:
        """Restore the last assumed state."""
        await super().async_added_to_hass()
        if (last_state := await self.async_get_last_state()) is not None and (
            last_state.state in (MediaPlayerState.ON, MediaPlayerState.OFF)
        ):
            self._attr_state = MediaPlayerState(last_state.state)

    # TCL TVs only have a power toggle code, no discrete on and off codes.
    @override
    async def async_turn_on(self) -> None:
        """Send the power code."""
        await self._send_code(TCLTVCode.POWER)
        self._attr_state = MediaPlayerState.ON
        self.async_write_ha_state()

    @override
    async def async_turn_off(self) -> None:
        """Send the power code."""
        await self._send_code(TCLTVCode.POWER)
        self._attr_state = MediaPlayerState.OFF
        self.async_write_ha_state()

    @override
    async def async_volume_up(self) -> None:
        """Send the volume up code."""
        await self._send_code(TCLTVCode.VOLUME_UP)

    @override
    async def async_volume_down(self) -> None:
        """Send the volume down code."""
        await self._send_code(TCLTVCode.VOLUME_DOWN)

    @override
    async def async_mute_volume(self, mute: bool) -> None:
        """Send the mute code, which toggles mute."""
        await self._send_code(TCLTVCode.MUTE)

    @override
    async def async_media_next_track(self) -> None:
        """Send the channel up code."""
        await self._send_code(TCLTVCode.CHANNEL_UP)

    @override
    async def async_media_previous_track(self) -> None:
        """Send the channel down code."""
        await self._send_code(TCLTVCode.CHANNEL_DOWN)
