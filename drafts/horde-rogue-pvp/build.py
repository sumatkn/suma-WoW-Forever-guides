"""Build standalone draft or check for stale output."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "guide.json").read_text(encoding="utf8"))
assert len(set(x[3] for x in data["items"])) == len(data["items"])
assert sum(x[1] for x in data["talents"]) == 32
assert sum(x[1] for x in data["ass"]) == 19
assert sum(x[1] for x in data["ass"][:8]) == 16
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
