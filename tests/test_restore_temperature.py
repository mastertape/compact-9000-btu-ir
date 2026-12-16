"""Regression tests for restored climate setpoints."""

from __future__ import annotations

import pytest
from homeassistant.core import State
from homeassistant.setup import async_setup_component
from homeassistant.util.unit_system import METRIC_SYSTEM, US_CUSTOMARY_SYSTEM
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.compact_9000_btu_ir.climate import Compact9000BtuClimate
from custom_components.compact_9000_btu_ir.const import DOMAIN

from .conftest import FakeEmitter


@pytest.fixture(autouse=True)
async def http(hass) -> None:
    """The integration registers a static path, so HTTP must exist."""
    assert await async_setup_component(hass, "http", {})


@pytest.mark.parametrize(
    ("units", "restored_temperature", "expected_c", "expected_display"),
    [
        (US_CUSTOMARY_SYSTEM, 68, 20, 68),
        (METRIC_SYSTEM, 20, 20, 20),
        (US_CUSTOMARY_SYSTEM, 120, 24, 75.2),
        (US_CUSTOMARY_SYSTEM, None, 24, 75.2),
        (METRIC_SYSTEM, float("nan"), 24, 24),
    ],
)
async def test_restore_temperature_and_turn_off(
    hass,
    emitter: FakeEmitter,
    monkeypatch,
    units,
    restored_temperature,
    expected_c,
    expected_display,
) -> None:
    """Restore a valid native setpoint and send OFF before any new setpoint."""
    hass.config.units = units
    entity_id = "climate.compact_9000_btu_ir"
    restored_entities = []

    async def restore_state(entity):
        restored_entities.append(entity)
        return State(entity_id, "cool", {"temperature": restored_temperature})

    monkeypatch.setattr(Compact9000BtuClimate, "async_get_last_state", restore_state)
    entry = MockConfigEntry(
        domain=DOMAIN, unique_id=DOMAIN, data={"entity_id": emitter.entity_id}
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    state = hass.states.get(entity_id)
    assert state.state == "cool"
    assert state.attributes["temperature"] == pytest.approx(expected_display, abs=0.5)
    assert restored_entities[0]._target_temp == expected_c
    assert not emitter.sent

    await hass.services.async_call(
        "climate", "turn_off", {"entity_id": entity_id}, blocking=True
    )
    assert hass.states.get(entity_id).state == "off"
    assert len(emitter.sent) == 1
