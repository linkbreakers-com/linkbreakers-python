"""The packaging and the README state what the package really needs.

They come from templates/ at each regeneration, so a fix made in a
generated file alone is lost at the next release.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(path):
    return (ROOT / path).read_text()


def test_readme_states_the_python_minimum_the_package_requires():
    minimum = re.search(r'^requires-python = ">=(\d+\.\d+)"$', read("pyproject.toml"), re.M).group(1)
    assert re.search(r'PYTHON_REQUIRES = ">= ' + re.escape(minimum) + '"', read("setup.py"))

    for readme in ("README.md", "templates/README.mustache"):
        assert re.findall(r"Python (\d+\.\d+)\+ support", read(readme)) == [minimum], readme


def test_pydantic_floor_is_one_the_package_works_with():
    # pydantic 2.0 fails on import (KeyError building CreateAgentRequest); 2.0.1 is the lowest that works.
    floors = {
        "requirements.txt": re.findall(r"^pydantic >= ([\d.]+)$", read("requirements.txt"), re.M),
        "setup.py": re.findall(r'"pydantic >= ([\d.]+)"', read("setup.py")),
        "pyproject.toml": re.findall(r'"pydantic \(>=([\d.]+)\)"', read("pyproject.toml")),
    }
    assert floors == {path: ["2.0.1"] for path in floors}
