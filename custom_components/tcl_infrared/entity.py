"""Base entity for the TCL Infrared integration."""

from homeassistant.components.infrared import InfraredEmitterConsumerEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.device_registry import DeviceInfo

from .const import CONF_INFRARED_ENTITY_ID, DOMAIN
from .rca import TCLTVCode


class TclInfraredEntity(InfraredEmitterConsumerEntity):
    """Base entity that sends TCL TV codes through an infrared emitter."""

    _attr_has_entity_name = True

    def __init__(self, entry: ConfigEntry, unique_id_suffix: str) -> None:
        """Initialize the entity."""
        self._infrared_emitter_entity_id = entry.data[CONF_INFRARED_ENTITY_ID]
        self._attr_unique_id = f"{entry.entry_id}_{unique_id_suffix}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="TCL TV",
            manufacturer="TCL",
        )

    async def _send_code(self, code: TCLTVCode) -> None:
        """Send a TCL TV code."""
        await self._send_command(code.to_command())
