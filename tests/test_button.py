"""Tests for the TCL Infrared button platform."""

from homeassistant.components.button import DOMAIN as BUTTON_DOMAIN, SERVICE_PRESS
from homeassistant.const import ATTR_ENTITY_ID, Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
import pytest
from pytest_homeassistant.common import MockConfigEntry, snapshot_platform
from pytest_homeassistant.components.common import (
    assert_availability_follows_source_entity,
)
from pytest_homeassistant.components.infrared import EMITTER_ENTITY_ID
from pytest_homeassistant.components.infrared.common import MockInfraredEmitterEntity
from syrupy.assertion import SnapshotAssertion

from custom_components.tcl_infrared.rca import TCLTVCode


@pytest.fixture
def platforms() -> list[Platform]:
    """Return the platforms to set up."""
    return [Platform.BUTTON]


@pytest.mark.usefixtures("init_integration")
async def test_entities(
    hass: HomeAssistant,
    snapshot: SnapshotAssertion,
    entity_registry: er.EntityRegistry,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test the button entities."""
    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)


@pytest.mark.parametrize(
    ("entity_id", "code"),
    [
        ("button.tcl_tv_power", TCLTVCode.POWER),
        ("button.tcl_tv_ok", TCLTVCode.OK),
        ("button.tcl_tv_input", TCLTVCode.INPUT),
        ("button.tcl_tv_menu", TCLTVCode.MENU),
        ("button.tcl_tv_number_7", TCLTVCode.NUM_7),
    ],
)
@pytest.mark.usefixtures("init_integration")
async def test_press(
    hass: HomeAssistant,
    mock_infrared_emitter_entity: MockInfraredEmitterEntity,
    entity_id: str,
    code: TCLTVCode,
) -> None:
    """Test pressing a button sends its code."""
    await hass.services.async_call(
        BUTTON_DOMAIN, SERVICE_PRESS, {ATTR_ENTITY_ID: entity_id}, blocking=True
    )

    [command] = mock_infrared_emitter_entity.send_command_calls
    assert command.get_raw_timings() == code.to_command().get_raw_timings()


@pytest.mark.usefixtures("init_integration")
async def test_availability_follows_emitter(hass: HomeAssistant) -> None:
    """Test the buttons follow the availability of the emitter."""
    await assert_availability_follows_source_entity(
        hass, "button.tcl_tv_power", [EMITTER_ENTITY_ID]
    )
