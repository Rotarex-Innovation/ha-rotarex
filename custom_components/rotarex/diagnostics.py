"""Diagnostics support for the Rotarex integration."""

from dataclasses import asdict
from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.core import HomeAssistant

from . import RotarexConfigEntry

# The entry title and unique ID are the account email address
TO_REDACT = {CONF_EMAIL, CONF_PASSWORD, "title", "unique_id"}
LATEST_SYNCHRONIZATIONS = 3


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: RotarexConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data
    return {
        "entry": async_redact_data(entry.as_dict(), TO_REDACT),
        "last_update_success": coordinator.last_update_success,
        "tanks": [
            {
                "guid": tank.guid,
                "name": tank.name,
                "synchronizations": len(tank.synch_datas),
                "latest_synchronizations": [
                    asdict(sync)
                    for sync in sorted(
                        (sync for sync in tank.synch_datas if sync.synch_date),
                        key=lambda sync: sync.synch_date,
                    )[-LATEST_SYNCHRONIZATIONS:]
                ],
            }
            for tank in coordinator.data.values()
        ],
    }
