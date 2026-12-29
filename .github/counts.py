import hashlib
import json
import os
import re
import sys
from pathlib import Path

temp = Path(os.environ["RUNNER_TEMP"])
release = json.loads((temp / "release.json").read_text())
assets = {a["name"]: a for a in release["assets"]}
files = [Path(p) for p in sys.argv[1:]]
rows = []
for path, label in zip(files, ["Android APK", "Windows ZIP", "Słowniki ZIP"], strict=True):
    asset = assets[path.name]
    if asset["digest"] != "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest():
        raise ValueError(path.name)
    rows.append(f'{label} **{asset["download_count"]}**')

marker = "<!-- download-counts -->"
block = marker + "\n**Pobrania tego wydania** · " + " · ".join(rows) + "\n\nGitHub zlicza pobrania załączników tego wydania. Aktualizacja jest zaplanowana co godzinę i może się opóźnić.\n" + marker

def update(text, block=block):
    for path in files:
        pattern = r'\(https://github\.com/Vincenty64/Locktopus-Download/(?:raw|releases/download)/[^)\s]+/' + re.escape(path.name) + r'\)'
        text = re.sub(pattern, "(" + assets[path.name]["browser_download_url"] + ")", text)
    if marker in text:
        return re.sub(marker + ".*?" + marker, block, text, flags=re.S)
    first, _, rest = text.partition("\n")
    return (first + "\n\n" + block + "\n" + rest).rstrip() + "\n"

readme = Path("README.md")
readme.write_text(update(readme.read_text()))
english = Path("README.en.md")
en_block = marker + "\n**Downloads for this release** · " + " · ".join(rows).replace("Słowniki ZIP", "Dictionaries ZIP") + "\n\nGitHub counts downloads of assets for this release. Updates are scheduled hourly and may be delayed.\n" + marker
english.write_text(update(english.read_text(), en_block))
notes = update(release["body"])
if notes.strip() != release["body"].strip():
    (temp / "notes.md").write_text(notes)
