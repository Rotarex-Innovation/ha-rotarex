"""Common fixtures for the Rotarex tests."""

from collections.abc import Generator
from datetime import datetime
from unittest.mock import AsyncMock, patch

from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
import pytest
from pytest_homeassistant.common import MockConfigEntry
from rotarex_dimes_srg_api import RotarexSyncData, RotarexTank

from custom_components.rotarex.const import DOMAIN


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations: None) -> None:
    """Load the integration from custom_components."""


@pytest.fixture
def mock_setup_entry() -> Generator[AsyncMock]:
    """Override async_setup_entry."""
    with patch(
        "custom_components.rotarex.async_setup_entry", return_value=True
    ) as mock_setup_entry:
        yield mock_setup_entry


@pytest.fixture
def mock_config_entry() -> MockConfigEntry:
    """Return the default mocked config entry."""
    return MockConfigEntry(
        domain=DOMAIN,
        title="test@example.com",
        unique_id="test@example.com",
        data={CONF_EMAIL: "test@example.com", CONF_PASSWORD: "test_password"},
    )


@pytest.fixture
def mock_rotarex_api() -> Generator[AsyncMock]:
    """Mock a RotarexApi client."""
    with (
        patch(
            "custom_components.rotarex.coordinator.RotarexApi", autospec=True
        ) as rotarex_api,
        patch("custom_components.rotarex.config_flow.RotarexApi", new=rotarex_api),
    ):
        api = rotarex_api.return_value
        api.fetch_tanks.return_value = [
            RotarexTank(
                guid="tank1-guid",
                name="Tank 1",
                synch_datas=[
                    RotarexSyncData(
                        synch_date=datetime(2024, 1, 1, 12, 0),
                        level=75.5,
                        battery=85.0,
                    ),
                    RotarexSyncData(
                        synch_date=datetime(2024, 1, 2, 12, 0),
                        level=70.0,
                        battery=80.0,
                    ),
                ],
            ),
            RotarexTank(
                guid="tank2-guid",
                name="Tank 2",
                synch_datas=[
                    RotarexSyncData(
                        synch_date=datetime(2024, 1, 1, 12, 0),
                        level=50.0,
                        battery=90.0,
                    ),
                ],
            ),
        ]
        yield api
