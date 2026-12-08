"""Check that CI tests the exact pyGrouw distribution installed by Home Assistant."""

from importlib.metadata import distribution
import json
from pathlib import Path
import re
import tomllib

import pygrouw

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "custom_components" / "grouw_ble_mower" / "manifest.json"


def test_installed_pygrouw_matches_runtime_pin() -> None:
    """Require one exact manifest pin and test the installed package, not local source."""
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    requirements = [
        requirement
        for requirement in manifest["requirements"]
        if re.match(r"(?i)^pygrouw\b", requirement)
    ]
    assert len(requirements) == 1
    requirement = requirements[0]
    pin = re.fullmatch(r"pygrouw==([^\s,;*]+)", requirement, flags=re.IGNORECASE)
    assert pin is not None, f"Expected an exact pyGrouw pin, got {requirement!r}"

    with (ROOT / "pyproject.toml").open("rb") as file:
        project = tomllib.load(file)
    dev_requirements = [
        dependency
        for dependency in project["dependency-groups"]["dev"]
        if re.match(r"(?i)^pygrouw\b", dependency)
    ]
    assert dev_requirements == [requirement]

    installed = distribution("pygrouw")
    assert installed.version == pin[1]
    assert pygrouw.__file__ is not None
    assert (
        Path(pygrouw.__file__).resolve()
        == Path(installed.locate_file("pygrouw/__init__.py")).resolve()
    )
