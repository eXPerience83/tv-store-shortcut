"""Verify the approved sources, actual TV exports and adaptive icon geometry."""

from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET

source = Path("artwork/source")
res = Path("app/src/main/res")
android = "{http://schemas.android.com/apk/res/android}"
for line in (source / "SHA256SUMS.txt").read_text().splitlines():
    digest, filename = line.split()
    if sha256((source / filename).read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Source mismatch: {filename}")

for density in ("mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi"):
    for name, folder, target in (
        ("icon", "mipmap", "ic_launcher"),
        ("banner-en", "drawable", "banner"),
        ("banner-es", "drawable-es", "banner"),
        ("banner-ca-valencia", "drawable-ca", "banner"),
    ):
        original = source / "tv-density" / density / (name + ".png")
        actual = res / f"{folder}-{density}" / (target + ".png")
        if original.read_bytes() != actual.read_bytes():
            raise SystemExit(f"Export mismatch: {actual}")

for layer, api in (("foreground", 26), ("monochrome", 33)):
    svg = ET.parse(source / f"icon-{layer}.svg").getroot()
    vector = ET.parse(res / f"drawable-v{api}/icon_{layer}.xml").getroot()
    group = svg.find("{*}g")
    transform = group.get("transform")
    if transform != "translate(30.75 30.75) scale(0.465)" or any(
        vector[0].get(android + attr) != value
        for attr, value in (("translateX", "30.75"), ("translateY", "30.75"),
                            ("scaleX", "0.465"), ("scaleY", "0.465"))
    ):
        raise SystemExit(f"Adaptive transform mismatch: {layer}")
    paths = [(node.get("d"), node.get("fill")) for node in group]
    actual = [(node.get(android + "pathData"), node.get(android + "fillColor")) for node in vector[0]]
    if paths != actual:
        raise SystemExit(f"Adaptive path mismatch: {layer}")
background = ET.parse(source / "icon-background.svg").find("{*}rect").get("fill")
if ET.parse(res / "values-v26/colors.xml").find("color").text != background:
    raise SystemExit("Adaptive background mismatch")
print("Verified artwork sources, 20 TV exports and adaptive layers")
