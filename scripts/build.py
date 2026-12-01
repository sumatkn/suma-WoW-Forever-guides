"""Run from any directory. Rendering never changes review or release state."""

import argparse
import json
from hashlib import sha256
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from guide import ROOT, Renderer, data, read, require, validate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check", action="store_true", help="fail on stale generated HTML"
    )
    parser.add_argument(
        "--release-check",
        action="store_true",
        help="require current passing editorial records",
    )
    parser.add_argument("--guide", help="select one manifest by guide ID")
    args = parser.parse_args()
    db = data()
    outputs = {}
    for path in sorted((ROOT / "guides").rglob("*.json")):
        g = read(path)
        if args.guide and g["id"] != args.guide:
            continue
        validate(g, db)
        destination = ROOT / "dist" / (g["id"] + ".html")
        require(destination not in outputs, "Duplicate guide identity")
        source_revision = sha256(
            json.dumps([g, db], sort_keys=True, ensure_ascii=False).encode()
        ).hexdigest()
        outputs[destination] = Renderer(g, db).render().encode(), source_revision
    require(outputs, "No manifests")
    for path, (content, source_revision) in outputs.items():
        digest = sha256(content).hexdigest()
        if args.check or args.release_check:
            require(path.read_bytes() == content, f"Stale render: {path.name}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(content)
        if args.release_check:
            record = read(ROOT / "reviews" / (path.stem + ".json"))
            require(
                record["sha256"] == digest
                and record["source_revision"] == source_revision
                and record["disposition"] == "pass"
                and all(
                    record["criteria"].get(k, {}).get("result")
                    in ("pass", "not applicable")
                    for k in (
                        "scope",
                        "evidence",
                        "playability",
                        "optimization",
                        "consistency",
                        "information",
                        "theme",
                        "function",
                        "value",
                    )
                ),
                f"Publication gate closed: {path.name}",
            )
        print(path.name, digest)


if __name__ == "__main__":
    main()
