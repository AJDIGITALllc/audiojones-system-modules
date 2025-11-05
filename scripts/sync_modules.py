import json
from pathlib import Path

modules = json.loads(Path("registry/modules.json").read_text())
for mod in modules.get("modules", []):
    print(f"Syncing module {mod['id']} → {mod['status']}")