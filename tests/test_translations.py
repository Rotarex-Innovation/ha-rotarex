"""Test the translations of the integration."""

import json
from pathlib import Path
import re
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers.translation import async_get_translations
import pytest

from custom_components.rotarex.const import DOMAIN

TRANSLATIONS = Path(__file__).parents[1] / "custom_components" / DOMAIN / "translations"
PLACEHOLDER = re.compile(r"\{\w+\}")


def _flatten(data: dict[str, Any], prefix: str = "") -> dict[str, str]:
    flat: dict[str, str] = {}
    for key, value in data.items():
        if isinstance(value, dict):
            flat |= _flatten(value, f"{prefix}{key}.")
        else:
            flat[f"{prefix}{key}"] = value
    return flat


ENGLISH = _flatten(json.loads((TRANSLATIONS / "en.json").read_text()))


@pytest.mark.parametrize(
    "path",
    [pytest.param(p, id=p.stem) for p in sorted(TRANSLATIONS.glob("*.json"))],
)
def test_translation_matches_english(path: Path) -> None:
    """Test every language has the English texts and placeholders."""
    texts = _flatten(json.loads(path.read_text()))

    assert texts.keys() == ENGLISH.keys()
    for key, english in ENGLISH.items():
        assert sorted(PLACEHOLDER.findall(texts[key])) == sorted(
            PLACEHOLDER.findall(english)
        ), key


async def test_home_assistant_loads_translations(hass: HomeAssistant) -> None:
    """Test Home Assistant picks the texts of the user's language."""
    texts = await async_get_translations(hass, "fr", "entity", [DOMAIN])

    assert texts[f"component.{DOMAIN}.entity.sensor.level.name"] == "Niveau"
