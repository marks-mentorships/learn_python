import re
import tomllib
from pathlib import Path

import pytest

from checks.helpers import ROOT, check, load


def project_file(name):
    folder = ROOT / Path(load("stage8", "uv_project").PROJECT).expanduser()  # an absolute path ignores ROOT
    if not folder.is_dir():
        pytest.fail(f"there is no folder {folder}: run `uv init --no-package booking-report` in your home folder")
    if folder.resolve() == ROOT or (folder / "curriculum.yaml").exists():
        pytest.fail("PROJECT is the course folder: make your project outside it")
    if not (folder / name).is_file():
        pytest.fail(f"there is no {name} in {folder}")
    return tomllib.loads((folder / name).read_text(encoding="utf-8"))


def names(requirements):
    return [re.match(r"[A-Za-z0-9._-]+", text)[0].lower() for text in requirements if isinstance(text, str)]


def test_duckdb_is_a_dependency():
    found = names(project_file("pyproject.toml").get("project", {}).get("dependencies", []))
    if "duckdb" not in found:
        pytest.fail("duckdb is not under dependencies in pyproject.toml: run `uv add duckdb` in the project folder")


def test_pytest_is_a_dev_dependency():
    data = project_file("pyproject.toml")
    if "pytest" not in names(data.get("dependency-groups", {}).get("dev", [])):
        pytest.fail("pytest is not in the dev group: run `uv add --dev pytest`")
    if "pytest" in names(data.get("project", {}).get("dependencies", [])):
        pytest.fail("pytest is also a normal dependency: run `uv remove pytest`, then `uv add --dev pytest`")


def test_locked_version():
    versions = [p.get("version") for p in project_file("uv.lock").get("package", []) if p["name"] == "duckdb"]
    check("LOCKED_DUCKDB", load("stage8", "uv_project").LOCKED_DUCKDB.strip(), versions[0] if versions else "a version (run uv add duckdb)")
