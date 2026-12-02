"""Print the latest Home Assistant version that also has a pytest-homeassistant release."""

import json
import sys
from urllib.request import urlopen

from packaging.version import Version


def releases(package: str) -> set[Version]:
    with urlopen(f"https://pypi.org/pypi/{package}/json") as response:
        data = json.load(response)
    return {Version(v) for v, files in data["releases"].items() if files}


channel = sys.argv[1]
versions = releases("homeassistant") & releases("pytest-homeassistant")
if channel == "stable":
    versions = {v for v in versions if not v.is_prerelease}
print(f"version={max(versions)}")
