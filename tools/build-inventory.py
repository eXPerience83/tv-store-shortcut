"""List verified build inputs with JARs, excluding metadata-only descriptors."""

import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

output = Path(sys.argv[1])
components = []
lock = []
verified = set()
for node in ET.parse("gradle/verification-metadata.xml").findall(".//{*}component"):
    group, name, version = (node.get(key) for key in ("group", "name", "version"))
    verified.add(f"{group}:{name}:{version}")
    if not any(item.get("name").endswith(".jar") for item in node):
        continue
    lock.append(f"{group}:{name}:{version}=classpath")
    components.append({"type": "library", "group": group, "name": name, "version": version,
                       "purl": f"pkg:maven/{group}/{name}@{version}"})

required = {line.split("=")[0] for path in ("buildscript-gradle.lockfile", "app/gradle.lockfile")
            for line in Path(path).read_text().splitlines() if not line.startswith(("#", "empty="))}
if not required or not required.issubset(verified):
    raise SystemExit(f"Unverified build dependencies: {sorted(required - verified)}")
(output / "gradle.lockfile").write_text("\n".join(lock) + "\n")
bom = {"bomFormat": "CycloneDX", "specVersion": "1.6", "version": 1, "components": components}
(output / "build.cdx.json").write_text(json.dumps(bom, indent=2) + "\n")
print(f"{len(required)} locked dependencies, {len(components)} verified build components")
