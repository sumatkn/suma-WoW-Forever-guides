"""Offline consistency checks for shared Forever mechanics."""
import json
from pathlib import Path

root = Path(__file__).parent
a, c = [json.loads((root / name).read_text(encoding="utf-8-sig"))
        for name in ("attributes.json", "combat.json")]
classes = a["classes"]
assert len(classes) == 9
for name, row in classes.items():
    assert (row["intPerSpellCrit"] is None) == (name in ("rogue", "warrior"))
    for series in (row["agiPerPhysicalCrit"], row["intPerSpellCrit"]):
        if series is not None:
            assert len(series) == 60 and all(x > 0 for x in series), name
r = classes["rogue"]
assert [r["agiPerPhysicalCrit"][n-1] for n in (1, 30, 60)] == [2.3, 13, 29]
assert (r["apPerStr"], r["apPerAgi"], r["rapPerAgi"]) == (1, 1, 2)
assert a["resources"]["hpPerStaAbove"] * 8 == 120
assert [(x-3)*a["ratingPerPoint"]["hit"] for x in c["baseline"]["equalPlayer"][:2]] == [20, 210]
assert c["rogue"]["spells"]["1329283"]["canMiss"] is False
assert c["rogue"]["agiPerDodge"]["otherLevels"] is None
print("Mechanics checks passed")
