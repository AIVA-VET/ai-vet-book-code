#!/usr/bin/env python3
"""Demo: load and display a .vet note."""
import json
from pathlib import Path

p = Path("/Users/studio/AIVA-VET/vetsorcery-datasets/soap-notes/demo-spay-recovery.vet.json")
note = json.loads(p.read_text())
print("Patient:", note["patient"].get("name"))
print("Species:", note["patient"].get("species"))
print("Assessment:", note["soap"].get("assessment"))
