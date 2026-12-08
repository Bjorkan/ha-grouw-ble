"""Use the config-entry test helper supplied by the active HA test environment."""

from importlib.util import find_spec

import pytest

module = (
    "pytest_homeassistant.common"
    if find_spec("pytest_homeassistant") is not None
    else "pytest_homeassistant_custom_component.common"
)
MockConfigEntry = pytest.importorskip(module).MockConfigEntry
