"""Tests for the integration diagnostic fields."""

import asyncio
from importlib.metadata import version
from types import SimpleNamespace
from unittest.mock import AsyncMock

from custom_components.grouw_ble_mower.diagnostics import (
    async_get_config_entry_diagnostics,
)


def test_diagnostics_reports_installed_pygrouw_version() -> None:
    """Report the library installed by Home Assistant."""
    domain = "grouw_ble_mower"
    hass = SimpleNamespace(
        data={domain: {}},
        async_add_executor_job=AsyncMock(side_effect=lambda job, name: job(name)),
    )
    entry = SimpleNamespace(
        domain=domain, entry_id="test", title="Mower", data={}, options={}
    )

    result = asyncio.run(async_get_config_entry_diagnostics(hass, entry))

    assert result["pygrouw_version"] == version("pygrouw")
