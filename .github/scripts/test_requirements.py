"""Print the requirements to test this integration against the installed Home Assistant.

Home Assistant installs the requirements of an integration and of its
dependencies on demand, so they are read from the installed manifests
instead of being pinned. Extra domains, such as integrations that react
to the same discovery data, can be passed as arguments.
"""

import json
from pathlib import Path
import sys

import homeassistant.components

components = Path(homeassistant.components.__path__[0])
manifest = json.loads(
    next(Path("custom_components").glob("*/manifest.json")).read_text()
)

requirements = set(manifest.get("requirements", []))
todo, seen = [*manifest.get("dependencies", []), *sys.argv[1:]], set()
while todo:
    domain = todo.pop()
    if domain in seen:
        continue
    seen.add(domain)
    core = json.loads((components / domain / "manifest.json").read_text())
    requirements.update(core.get("requirements", []))
    todo.extend(core.get("dependencies", []))

print("\n".join(sorted(requirements)))
