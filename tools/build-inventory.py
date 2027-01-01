"""List verified build inputs with JARs, excluding metadata-only descriptors."""

import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

output = Path(sys.argv[1])
components = []
lock = []
for node in ET.parse("gradle/verification-metadata.xml").findall(".//{*}component"):
    if node.get("name").endswith("-bom") or node.get("name") == "kotlinx-coroutines-core":
        continue
    if not any(item.get("name").endswith(".jar") for item in node):
        continue
    group, name, version = (node.get(key) for key in ("group", "name", "version"))
    lock.append(f"{group}:{name}:{version}=classpath")
    components.append({"type": "library", "group": group, "name": name, "version": version,
                       "purl": f"pkg:maven/{group}/{name}@{version}"})

required = {line for line in Path("buildscript-gradle.lockfile").read_text().splitlines()
            if line.endswith("=classpath") and "-bom:" not in line and ":kotlinx-coroutines-core:" not in line}
if not required or not required.issubset(lock):
    raise SystemExit("Missing buildscript dependencies in verified JAR inventory")
(output / "gradle.lockfile").write_text("\n".join(lock) + "\n")
bom = {"bomFormat": "CycloneDX", "specVersion": "1.6", "version": 1, "components": components}
(output / "build.cdx.json").write_text(json.dumps(bom, indent=2) + "\n")
print(f"{len(required)} locked dependencies, {len(components)} verified build components")
