"""Tests for config flow, setup and climate entity."""

from __future__ import annotations

import probatio
import pytest
from homeassistant.config_entries import SOURCE_USER, ConfigEntryState
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import entity_registry as er
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.compact_9000_btu_ir.const import DOMAIN

from .conftest import FakeEmitter


@pytest.fixture(autouse=True)
async def http(hass) -> None:
    """The integration registers a static path, so the http component must exist."""
    assert await async_setup_component(hass, "http", {})


async def test_user_flow_form_is_serializable_and_creates_entry(
    hass, emitter: FakeEmitter
) -> None:
    """The setup form serializes for the UI and creates one entry."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    # Regression: a custom validator in the schema crashes the UI form.
    probatio.to_field_list(
        result["data_schema"], custom_serializer=cv.custom_serializer
    )

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {"entity_id": emitter.entity_id}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"]["entity_id"] == emitter.entity_id


async def test_second_entry_is_aborted(hass, emitter: FakeEmitter) -> None:
    """Only one config entry is allowed."""
    MockConfigEntry(domain=DOMAIN, unique_id=DOMAIN, data={}).add_to_hass(hass)
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    assert result["type"] is FlowResultType.ABORT


async def test_setup_creates_climate_and_unloads(hass, emitter: FakeEmitter) -> None:
    """The entry loads, creates the climate entity and unloads cleanly."""
    entry = MockConfigEntry(
        domain=DOMAIN, unique_id=DOMAIN, data={"entity_id": emitter.entity_id}
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.state is ConfigEntryState.LOADED
    assert er.async_get(hass).entities.get_entries_for_config_entry_id(entry.entry_id)

    assert await hass.config_entries.async_unload(entry.entry_id)
    assert entry.state is ConfigEntryState.NOT_LOADED


async def test_climate_reports_target_temperature(hass, emitter: FakeEmitter) -> None:
    """The assumed target temperature is exposed and follows set_temperature."""
    entry = MockConfigEntry(
        domain=DOMAIN, unique_id=DOMAIN, data={"entity_id": emitter.entity_id}
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    state = hass.states.get("climate.compact_9000_btu_ir")
    assert state.attributes["temperature"] == 24

    await hass.services.async_call(
        "climate",
        "set_temperature",
        {"entity_id": "climate.compact_9000_btu_ir", "temperature": 20},
        blocking=True,
    )
    state = hass.states.get("climate.compact_9000_btu_ir")
    assert state.attributes["temperature"] == 20
    assert len(emitter.sent) == 1
