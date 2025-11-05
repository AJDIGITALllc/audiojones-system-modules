#!/usr/bin/env python3
"""
Export registry data to JSON format for consumption by other repos.
"""
import json
from pathlib import Path

def export_registry():
    registry_dir = Path("registry")
    if not registry_dir.exists():
        print("❌ Registry directory not found")
        return
    
    output = {}
    for json_file in registry_dir.glob("*.json"):
        key = json_file.stem.replace("-", "_")
        with open(json_file, 'r') as f:
            output[key] = json.load(f)
    
    output_file = Path(".specify/.out/full-registry.json")
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, 'w') as f:
        json.dump(output, f, indent=2)
    
    print(f"✅ Registry exported to {output_file}")

if __name__ == "__main__":
    export_registry()