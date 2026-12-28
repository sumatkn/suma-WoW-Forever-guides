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
# Form-specific AP must not leak into the Druid base record.
druid = classes["druid"]
assert druid["apPerAgi"] == 0
assert druid["forms"]["cat"]["apPerAgi"] == 1
assert druid["forms"]["cat"]["source"] in a["sources"]
ratings = a["level60RatingPerPoint"]
assert ratings["haste"] == ratings["expertise"] == 10
assert ratings["source"] == "combat.json#sources/caps" and "caps" in c["sources"]

npc = c["reportedNpcTargets"]
assert npc["status"] == "provisional"
assert npc["plusOne"] == [5.2, 24.2, 5, 5.5, 5]
assert npc["plusTwo"] == [5.4, 24.4, 6, 6, 5]
assert c["baseline"]["equalPlayer"] == c["baseline"]["equalNpc"] == [5, 24, 4]
assert c["baseline"]["bossFrontalParry"]["status"] == "disputed"
raid = c["raidEvidence"]
special, white, spell = c["baseline"]["raidBoss"]
assert (special, white, spell) == (8, 27, 17)
assert white - special == raid["physical"]["dualWield"]["penalty"]
assert white - raid["fury"]["maxFuriousPrecisionOffHandBonus"] == 17
assert raid["fury"]["mainHandBonus"] == 0
assert raid["spells"]["mageCastsAtLeast17"] == {"casts": 1751, "misses": 0}
assert raid["spells"]["mageCastsAtLeast16Below17"]["misses"] > 0
assert raid["physical"]["allHunterShots"]["blocks"] is None
assert raid["glancing"]["exactCritSuppression"] is None
assert c["spellPiercing"]["bonusStepPercent"] == 10
for record in (npc, raid["physical"], raid["fury"], raid["spells"],
               raid["spells"]["roguePoisons"], raid["glancing"], c["spellPiercing"]):
    assert record["source"] in c["sources"]
assert raid["spells"]["roguePoisons"]["guidanceSource"] in c["sources"]
for source in (*a["sources"].values(), *c["sources"].values()):
    assert source["edition"] == "Forever" and source["url"].startswith("https://")
    assert source["checked"] and source["fields"] and source["observation"]
print("Mechanics checks passed")
