"""Offline consistency checks for shared Forever mechanics."""
import json
import re
from math import isclose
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
assert raid["physical"]["dualWield"]["endpointMeasured"] is False
assert raid["physical"]["singleWeaponAutoSample"] is None
piercing = c["spellPiercing"]
assert piercing["partialResistStepPercent"] == 10
assert piercing["bonusStepPercent"] == 10
for record in (npc, raid["physical"], raid["fury"], raid["spells"],
               raid["spells"]["roguePoisons"], raid["glancing"], c["spellPiercing"]):
    assert record["source"] in c["sources"]
assert raid["spells"]["roguePoisons"]["guidanceSource"] in c["sources"]
# Field paths are local to each file unless prefixed with "attributes.".
for document in (a, c):
    for source in document["sources"].values():
        assert source["edition"] == "Forever" and source["url"].startswith("https://")
        assert source["checked"] and source["fields"] and source["observation"]
        for path in source["fields"]:
            value = document
            if path.startswith("attributes."):
                value = a
                path = path.split(".", 1)[1]
            for key in path.split("."):
                assert key in value, (source["title"], path)
                value = value[key]


# Resolve every citation against the two dated snapshots, offline.
spells = json.loads((root / "spells.json").read_text(encoding="utf-8-sig"))
assert spells["edition"] == "Forever" and spells["reviewed"] == "2026-12-29"
sources = spells["sources"]
seen = set()
for prefix, path in spells["references"].items():
    note = (root.parents[1] / path).read_text(encoding="utf-8-sig")
    for line in note.splitlines():
        if not re.match(rf"^\| {prefix}\d\d ", line):
            continue
        who, links, when, observation = (x.strip() for x in line.split("|")[1:-1])
        key, publisher = who.split(" ", 1)
        assert key not in seen and observation
        seen.add(key)
        source = sources[key]
        assert (publisher, when) == (source["publisher"], source["observedAndBuild"]), key
        urls = re.findall(r"\]\((https://[^)]+)\)", links)
        assert urls and urls == source["urls"], key
        if key in ("S02", "A05"):
            article = urls[0].split("/")[-1]
            assert source["canonicalArticle"].startswith(
                f"https://news.blizzard.com/en-gb/article/{article}/")
assert seen == set(sources)

# Independent review manifest. Changing status or evidence needs a deliberate review.
expected = {
    "inputs": {
        "attributes": "corroborated S01 S16",
        "spellHit": "corroborated S16",
        "piercing": "corroborated S17",
        "ordinaryMagic": "corroborated S18",
        "championOfTheLight": "corroborated S02",
        "arcaneBlast": "corroborated S03",
        "pairedWeapon": "corroborated S04",
        "fireball": "corroborated S06",
        "frostbolt": "corroborated S06",
        "fireBlast": "corroborated S06",
        "iceLance": "corroborated S07",
        "rankScaling": "corroborated S08",
        "corruption": "corroborated S09 S08",
        "righteousness": "corroborated S11",
        "fury": "corroborated S12",
        "command": "corroborated S14",
        "arcaneExplosion": "corroborated A02 A04",
        "consecration": "corroborated A05 A06 A08",
    },
    "observations": {
        "resistance": "verified-live S17",
        "independentRolls": "verified-live S05 A03",
        "championRank5": "verified-live S02",
        "iceLanceFrozen": "verified-live S07",
        "lowRanks": "verified-live S08 A03",
        "historicalFury": "verified-live S13",
        "couriersClasp": "verified-live S13 A06",
        "conviction": "verified-live S15",
        "blizzard": "verified-live A01 S10",
        "arcaneExplosionCoverage": "verified-live A01",
        "consecrationSplit": "verified-live A06",
    },
    "researchOnly": {
        "npcHit": "provisional S16",
        "sheetCritCap": "unknown S18",
        "spellPowerCap": "unknown S05",
        "temporaryInt": "unknown S02",
        "healingBudget": "provisional S04",
        "frostboltRank5Max": "disputed S06",
        "corruptionRolls": "provisional S09",
        "currentClasp": "unknown S13",
        "judgementRolls": "provisional S15",
        "blizzardMisses": "unknown A01",
        "areaReduction": "provisional A04",
        "consecrationRolls": "provisional A06",
        "markTiming": "provisional A07",
    },
}
used = set()
for group, claims in expected.items():
    assert set(spells[group]) == set(claims), group
    for name, evidence in claims.items():
        claim = spells[group][name]
        assert [claim["status"], *claim["sources"]] == evidence.split(), name
        assert claim["scope"] and (claim["value"] is None) == (claim["status"] == "unknown"), name
        used.update(claim["sources"])
assert used == seen


def values(group):
    return {key: row["value"] for key, row in spells[group].items()}


def resolve(ref):
    filename, path = ref.split("#")
    record = {"attributes.json": a, "combat.json": c}[filename]
    for part in path.split("/"):
        record = record[part]
    return record


inputs = values("inputs")
observed = values("observations")
research = values("researchOnly")
stats = inputs["attributes"]
assert stats["defaultSPPerInt"] == 0
mana = resolve(stats["mana"])
assert (mana["threshold"], mana["manaPerIntAbove"]) == (20, 15)
mage = resolve(stats["classes"])["mage"]["intPerSpellCrit"]
rating = resolve(stats["ratings"])
assert [round(10 / mage[n-1], 3) for n in (30, 60)] == [0.366, 0.168]
assert round(20 / mage[59] + 28 / rating["crit"], 2) == 2.34
hit = inputs["spellHit"]
targets = resolve(hit["targets"])
assert resolve(hit["sample"]) == raid["spells"]
assert targets["columns"][2] == "offensiveSpell"
assert [targets[k][2] * rating["hit"] for k in ("equalPlayer", "equalNpc", "raidBoss")] == [40, 40, 170]
assert [max(0, targets["raidBoss"][2] - bonus) * rating["hit"] for bonus in (6, 18)] == [110, 0]
assert resolve(research["npcHit"]) == npc and npc["status"] == "provisional"
assert [npc[k][2] for k in ("plusOne", "plusTwo")] == [5, 6]
assert resolve(inputs["piercing"]) == piercing
resist = observed["resistance"]
assert resist["maxRegularResistPercent"] == 70
assert 200 * (1 - resist["additionalResistPercent"] / 100) == 50
assert [round(200 * (1 + x / 100)) for x in resist["observedBonusPercent"]] == [220, 240]

talent = inputs["championOfTheLight"]
assert talent["maxRank"] * talent["perRank"] == observed["championRank5"]["share"] == .6
buff = inputs["arcaneBlast"]
assert [200 * buff["perStack"] * n for n in range(1, buff["maxStacks"] + 1)] == [24, 48, 72, 96]
fire = inputs["fireball"]
frost = inputs["frostbolt"]["byRank"]
assert fire["byRank"] == [.429, .571, .714, .857] + [1] * 7
assert frost == [.407, .489, .597, .706] + [.814] * 7
assert research["frostboltRank5Max"]["candidates"] == [108, 109]
assert sum(fire["rank5Base"]) / 2 + 200 * fire["byRank"][4] == 336
assert isclose(200 * inputs["fireBlast"]["coefficient"], 85.8)
normal = 500 + 200 * frost[4]
magic = inputs["ordinaryMagic"]
crit = magic["critMultiplier"]
assert magic["effectiveCritCeilingPercent"] == 100
assert isclose(normal, 662.8) and isclose(normal * crit, 994.2)
assert isclose(.95 * 500 * (1 + .20 * (crit - 1)), 522.5)
ice = inputs["iceLance"]
assert ice["approxCoefficient"] == round((173.3 - 147.1) / 228.5, 3)
assert isclose(200 * ice["approxCoefficient"] * observed["iceLanceFrozen"]["multiplier"], 92)
dot = inputs["corruption"]
ticks = dot["rank6Seconds"] / dot["periodSeconds"]
tick = dot["rank6BaseTotal"] / ticks + 200 * dot["perTick"]
assert ticks == 6 and tick == 97 and tick * ticks == 582 and tick * 3 == 291
assert dot["rank1Seconds"] / dot["periodSeconds"] * dot["perTick"] == .8

fury = inputs["fury"]
old = observed["historicalFury"]
assert (old["build"], fury["ranks3to7ChangedIn"], fury["clientBuild"]) == (70938, 71309, 71619)
assert old["coefficient"] == .429 and isclose(200 * fury["coefficient"], 70.4)
assert inputs["righteousness"]["coefficient"] == inputs["command"]["coefficient"] == .429
assert isclose(sum(inputs["righteousness"]["rank8Base"]) / 2 + 200 * .429, 255.8)
assert inputs["command"]["rank5Conditional"] == [339, 373]
assert research["judgementRolls"]["doubleCommandSP"] is False
clasp = observed["couriersClasp"]
assert clasp["build"] == old["build"] and clasp["item"] == 279833
assert not any(clasp[k] for k in ("sealOfFury", "judgementOfFury", "flatConsecration"))
ground = inputs["consecration"]
assert clasp["markedConsecration"] and isclose(clasp["bonusSP"] * ground["perMarkedTick"], .42)
assert ground["flatPerTick"] == 12
assert ground["flatPerTick"] + ground["extraPerMarkedTick"] + 250 * ground["perMarkedTick"] == 49.5

snow = observed["blizzard"]
assert (snow["includedTicks"], snow["aboveCap"], snow["observedThrough"]) == (4086+2599, 3218+2026, 103)
assert observed["arcaneExplosionCoverage"]["maxEnemies"] == 11
assert snow["perTick"] == ground["perMarkedTick"] == .042
assert inputs["arcaneExplosion"]["perHit"] == .143
assert observed["lowRanks"]["arcaneExplosion1"] == .98
assert snow["fullThrough"] == 20 and snow["ticks"] == ground["ticks"] == 8
assert ground["markedLimit"] == 4
for rank, total in (("rank1", 35.042), ("rank6", 156.542)):
    assert isclose(snow[rank]["base"] + 251 * snow["perTick"], total)

# Hypothetical full coverage at +100 SP. Only Blizzard has measured large pulls.
for n, measured, modeled in [(10, 336, (143, 134.4)), (20, 672, (286, 134.4)),
                             (21, 672, (286, 128)), (40, 672, (286, 67.2))]:
    scale = min(1, snow["fullThrough"] / n)
    assert isclose(100 * snow["perTick"] * snow["ticks"] * n * scale, measured)
    capped = (snow["rank6"]["base"] + 251 * snow["perTick"]) * scale
    if n == 40:
        assert isclose(capped, 78.271)
    model = min(1, research["areaReduction"]["fullThrough"] / n)
    explosion = 100 * inputs["arcaneExplosion"]["perHit"] * n * model
    marked = 100 * ground["perMarkedTick"] * min(n, ground["markedLimit"]) * ground["ticks"] * model
    assert (round(explosion, 3), round(marked, 3)) == modeled

print("Mechanics checks passed")
