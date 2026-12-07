"""Fixtures for the Compact 9000 BTU IR tests."""

from __future__ import annotations

import pytest
from homeassistant.components.infrared import InfraredEmitterEntity
from homeassistant.components.infrared.const import DATA_COMPONENT
from homeassistant.core import HomeAssistant
from homeassistant.setup import async_setup_component

pytest_plugins = "pytest_homeassistant_custom_component"


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Enable loading of this repository's custom integration."""
    return


class FakeEmitter(InfraredEmitterEntity):
    """Infrared emitter that records the commands it is asked to send."""

    _attr_has_entity_name = True

    def __init__(self, name: str = "Fake emitter", unique_id: str = "fake_1") -> None:
        self._attr_name = name
        self._attr_unique_id = unique_id
        self.sent: list = []

    async def async_send_command(self, command) -> None:
        self.sent.append(command)


async def _add_emitter(hass: HomeAssistant, emitter: FakeEmitter) -> FakeEmitter:
    assert await async_setup_component(hass, "infrared", {})
    await hass.data[DATA_COMPONENT].async_add_entities([emitter])
    await hass.async_block_till_done()
    return emitter


@pytest.fixture
async def emitter(hass: HomeAssistant) -> FakeEmitter:
    """Return a registered fake infrared emitter."""
    return await _add_emitter(hass, FakeEmitter())


@pytest.fixture
async def second_emitter(hass: HomeAssistant, emitter: FakeEmitter) -> FakeEmitter:
    """Return a second registered fake infrared emitter."""
    return await _add_emitter(hass, FakeEmitter("Second emitter", "fake_2"))
