"""Tests for the TCL Infrared media player platform."""

from typing import Any

from homeassistant.components.media_player import (
    DOMAIN as MEDIA_PLAYER_DOMAIN,
    SERVICE_MEDIA_PLAY,
    SERVICE_MEDIA_STOP,
    SERVICE_TURN_OFF,
    SERVICE_TURN_ON,
    SERVICE_VOLUME_DOWN,
    SERVICE_VOLUME_MUTE,
    SERVICE_VOLUME_UP,
    MediaPlayerState,
)
from homeassistant.const import ATTR_ENTITY_ID, STATE_UNKNOWN, Platform
from homeassistant.core import HomeAssistant, State
from homeassistant.helpers import entity_registry as er
import pytest
from pytest_homeassistant.common import (
    MockConfigEntry,
    mock_restore_cache,
    snapshot_platform,
)
from pytest_homeassistant.components.common import (
    assert_availability_follows_source_entity,
)
from pytest_homeassistant.components.infrared import EMITTER_ENTITY_ID
from pytest_homeassistant.components.infrared.common import MockInfraredEmitterEntity
from syrupy.assertion import SnapshotAssertion

from custom_components.tcl_infrared.rca import TCLTVCode

ENTITY_ID = "media_player.tcl_tv"


@pytest.fixture
def platforms() -> list[Platform]:
    """Return the platforms to set up."""
    return [Platform.MEDIA_PLAYER]


@pytest.mark.usefixtures("init_integration")
async def test_entities(
    hass: HomeAssistant,
    snapshot: SnapshotAssertion,
    entity_registry: er.EntityRegistry,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test the media player entity."""
    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)


@pytest.mark.parametrize(
    ("service", "service_data", "code", "expected_state"),
    [
        (SERVICE_TURN_ON, {}, TCLTVCode.POWER, MediaPlayerState.ON),
        (SERVICE_TURN_OFF, {}, TCLTVCode.POWER, MediaPlayerState.OFF),
        (SERVICE_MEDIA_PLAY, {}, TCLTVCode.PLAY, MediaPlayerState.PLAYING),
        (SERVICE_MEDIA_STOP, {}, TCLTVCode.STOP, MediaPlayerState.IDLE),
        (SERVICE_VOLUME_UP, {}, TCLTVCode.VOLUME_UP, STATE_UNKNOWN),
        (SERVICE_VOLUME_DOWN, {}, TCLTVCode.VOLUME_DOWN, STATE_UNKNOWN),
        (
            SERVICE_VOLUME_MUTE,
            {"is_volume_muted": True},
            TCLTVCode.MUTE,
            STATE_UNKNOWN,
        ),
    ],
)
@pytest.mark.usefixtures("init_integration")
async def test_actions(
    hass: HomeAssistant,
    mock_infrared_emitter_entity: MockInfraredEmitterEntity,
    service: str,
    service_data: dict[str, Any],
    code: TCLTVCode,
    expected_state: str,
) -> None:
    """Test each action sends its code and sets the assumed state."""
    await hass.services.async_call(
        MEDIA_PLAYER_DOMAIN,
        service,
        {ATTR_ENTITY_ID: ENTITY_ID, **service_data},
        blocking=True,
    )

    [command] = mock_infrared_emitter_entity.send_command_calls
    assert command.get_raw_timings() == code.to_command().get_raw_timings()
    state = hass.states.get(ENTITY_ID)
    assert state
    assert state.state == expected_state


@pytest.mark.parametrize(
    ("restored_state", "expected_state"),
    [
        (MediaPlayerState.ON, MediaPlayerState.ON),
        (MediaPlayerState.OFF, MediaPlayerState.OFF),
        (MediaPlayerState.PLAYING, MediaPlayerState.PLAYING),
        (MediaPlayerState.IDLE, MediaPlayerState.IDLE),
        (MediaPlayerState.PAUSED, STATE_UNKNOWN),
    ],
)
@pytest.mark.usefixtures("mock_infrared_emitter_entity")
async def test_restore_state(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    restored_state: str,
    expected_state: str,
) -> None:
    """Test the assumed power state is restored."""
    mock_restore_cache(hass, [State(ENTITY_ID, restored_state)])
    mock_config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(mock_config_entry.entry_id)
    await hass.async_block_till_done()

    state = hass.states.get(ENTITY_ID)
    assert state
    assert state.state == expected_state


@pytest.mark.usefixtures("init_integration")
async def test_availability_follows_emitter(hass: HomeAssistant) -> None:
    """Test the media player follows the availability of the emitter."""
    await assert_availability_follows_source_entity(
        hass, ENTITY_ID, [EMITTER_ENTITY_ID]
    )
