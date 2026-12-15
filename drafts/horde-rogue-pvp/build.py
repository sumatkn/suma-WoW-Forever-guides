"""Build standalone draft or check for stale output."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "guide.json").read_text(encoding="utf8"))
rules = json.loads((root / "talent-rules.json").read_text(encoding="utf8"))
data["talentCaps"] = {name: cap for tree in rules["trees"] for name, (_, cap) in tree.items()}
for group in ("talents", "ass", "mobility"):
    assert all(name in data["talentCaps"] for name, _, _ in data[group])
assert set(data["trainingFocus"]) == {n for n in data["train"] if int(n) >= 20}
assert all(enemy in data["opponents"] for enemy, _ in data["trainingFocus"].values())
for responses in data["opponents"].values():
    levels = [level for level, _ in responses]
    assert levels[0] == 10 and levels == sorted(set(levels))
data["legacy"] = json.loads((root.parents[1] / "data/legacy/talented.json").read_text(encoding="utf8"))
data["vendors"] = json.loads((root.parents[1] / "data/pvp/horde-hall-of-legends.json").read_text(encoding="utf8"))
data["defilers"] = json.loads((root.parents[1] / "data/pvp/horde-defilers.json").read_text(encoding="utf8"))
data["frostwolf"] = json.loads((root.parents[1] / "data/pvp/horde-frostwolf.json").read_text(encoding="utf8"))
data["warsong"] = json.loads((root.parents[1] / "data/pvp/horde-warsong.json").read_text(encoding="utf8"))
data["darkspear"] = json.loads((root.parents[1] / "data/pvp/horde-darkspear.json").read_text(encoding="utf8"))
raiders = data["darkspear"]
assert len(raiders["evidence"]) == 43
assert len({x[3] for x in raiders["items"]}) == len(raiders["items"]) == 14
assert all(x[1] == 2 and x[7] > 0 and str(x[3]) in raiders["evidence"] for x in raiders["items"])
assert [x[0] for x in raiders["items"] if x[2] == 3] == [38, 48, 58]
wsg = data["warsong"]["items"]
assert len(wsg) == len({row[3] for row in wsg}) == 33
assert all(row[1] == 0 and row[7] > 0 and str(row[3]) in data["warsong"]["evidence"] for row in wsg)
assert all(sum(row[0] == level and row[2] in (2,3) for row in wsg) == 5 for level in range(18,59,10))
inventory = {row[3]: row for row in data["items"]}
for faction in ("defilers", "frostwolf", "warsong", "darkspear"):
    for entry in data[faction]["items"]:
        inventory[entry[3]] = entry
data["items"] = list(inventory.values())
assert sum(group["count"] for group in data["vendors"].values() if isinstance(group,dict)) == 51
assert data["legacy"]["required"] + data["legacy"]["maxRank"] == 10
assert sum(t[1] for t in data["mobility"]) == 9
items = {row[3]: row for row in data["items"]}
for key in ("kits", "shortcuts"):
    for chapter, kit in zip(data["chapters"][1:], data[key][1:], strict=True):
        assert len(kit) == 17
        for item in kit:
            if isinstance(item, int):
                assert items[item][0] <= chapter[1], (chapter[1], item)
assert len(data["swaps"]) == len(data["chapters"])
for chapter, choices in zip(data["chapters"], data["swaps"], strict=True):
    for item, reason in choices:
        assert items[item][0] <= chapter[1] and reason.strip()
for kit in data["kits"][1:] + data["shortcuts"][1:]:
    assert kit[12] == 274444
    assert not {19325, 21563}.issubset(kit)
assert sum(t[1] for t in data["talents"][:14]) == 25
assert data["talents"][16][:2] == ["Dirty Tricks", 1]
assert len(set(x[3] for x in data["items"])) == len(data["items"])
assert sum(x[1] for x in data["talents"]) == 32
assert sum(x[1] for x in data["ass"]) == 19
assert sum(x[1] for x in data["ass"][:7]) == 16
# Audit slot restrictions independently of the available character settings.
slots = ["Head", "Neck", "Shoulder", "Back", "Chest", "Wrist", "Hands",
         "Waist", "Legs", "Feet", "Finger", "Finger", "Trinket", "Trinket",
         "Main hand", "Off hand", "Ranged"]
for plan in data["kits"][1:] + data["shortcuts"][1:]:
    ids = [key for key in plan if isinstance(key, int)]
    assert len(ids) == len(set(ids))
    for slot, key in zip(slots, plan, strict=True):
        if not isinstance(key, int):
            continue
        kind = items[key][5]
        if slot == "Main hand":
            assert kind in {"Sword", "Dagger", "MH mace", "Mace", "MH fist"} and key != 12939
        elif slot == "Off hand":
            assert kind in {"Sword", "Dagger", "Mace", "OH fist"} and key not in {12940, 2244}
        else:
            assert slot == kind, (slot, key)
for index, chapter in enumerate(data["chapters"][2:], 2):
    section = data["campaign"][str(index)]
    milestones = [row[0] for row in section["stages"]]
    assert sorted(set(milestones)) == milestones
    assert milestones[0] == chapter[0] and milestones[-1] == chapter[1]
    assert len(section["checkLevels"]) == len(chapter[7].split("|"))
    for level, key, *_ in section["rewards"]:
        assert items[key][0] == level, (key, level)
for lower, upper, reason in data["campaign"]["6"]["upgrades"]:
    before, after = items[lower], items[upper]
    assert (before[0], after[0]) == (50, 60) and reason.strip()
    assert before[1:3] == after[1:3] and before[4:6] == after[4:6]
    assert before[7] > 0 and after[7] > 0 and upper in data["kits"][6]
assert set(data["references"]).issubset(data["sources"])
assert len(set(data["sources"])) == len(data["sources"])
template = (root / "template.html").read_text(encoding="utf8")
assert template.count("__DATA__") == 1
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
output = template.replace("__DATA__", payload).encode()
dest = root.parents[1] / "dist" / (data["id"] + ".html")
if "--check" in sys.argv:
    assert dest.read_bytes() == output, "stale HTML"
else:
    dest.parent.mkdir(exist_ok=True)
    dest.write_bytes(output)
