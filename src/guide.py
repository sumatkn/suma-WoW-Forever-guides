"""Offline guide compiler. Authoring and editorial sign-off happen outside this module."""

from html import escape
from pathlib import Path
import json
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"\[\[([a-z0-9-]+)\]\]")
KEY = re.compile(r"[a-z][a-z0-9-]*")
LOCATION_TOKEN = re.compile(r"\[\[loc:([a-z0-9-]+)\]\]")
JUMP_TOKEN = re.compile(r"\[\[jump:([a-z0-9-]+)\|([^\[\]]+)\]\]")
DIFFICULTY = ["Orange", "Yellow", "Green", "Grey"]
THEME_ROLES = ("faction", "class", "race", "subject")
STAT_STYLES = {"Spell Damage": "spell", "Intellect": "int", "Attack Power": "ap",
               "Strength": "str", "Agility": "agi", "Stamina": "sta", "Spirit": "spi",
               "Fishing": "fish", "Fishing Skill": "fish", "Critical Strike": "crit",
               "Hit Chance": "hit", "Armor": "def", "Defense": "def", "Healing": "heal"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate key: {key}")
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text(), object_pairs_hook=unique_fields)


def data():
    return {path.stem: read(path) for path in sorted((ROOT / "data").glob("*.json"))}


def positive(value, minimum=1):
    return type(value) is int and value >= minimum


def url(value):
    parsed = urlsplit(value)
    require(
        parsed.scheme == "https" and parsed.hostname and not parsed.username,
        "Invalid source URL",
    )
    return escape(value, quote=True)


def money(copper):
    gold, remainder = divmod(copper, 10000)
    silver, copper = divmod(remainder, 100)
    return (
        " ".join(
            f"{n}{unit}" for n, unit in [(gold, "g"), (silver, "s"), (copper, "c")] if n
        )
        or "0c"
    )


def money_markup(copper):
    gold, remainder = divmod(copper, 10000)
    silver, copper = divmod(remainder, 100)
    units = [(gold, "gold", "g"), (silver, "silver", "s"), (copper, "copper", "c")]
    return " ".join(f'<span class="currency-{name}">{amount}{suffix}</span>'
                    for amount, name, suffix in units if amount) or '<span class="currency-copper">0c</span>'


def check_source(db, key):
    source = db["sources"][key]
    require(
        source["edition"] == "Forever" and source["status"] == "live",
        f"Ineligible evidence: {key}",
    )
    url(source["url"])


def check_coordinates(coords, key):
    require(isinstance(coords, list) and len(coords) == 2 and
            all(type(v) in (int, float) and 0 <= v <= 100 for v in coords),
            f"Invalid coordinates: {key}")


def check_location(db, key):
    rec = db["locations"][key]
    check_source(db, rec["source"])
    require(rec["status"] == "live" and rec["kind"] in ("fixed", "distributed", "area")
            and rec.get("name") and rec.get("area"), f"Invalid location: {key}")
    coords = rec.get("coordinates")
    role = rec.get("coordinate_role")
    if coords is not None:
        check_coordinates(coords, key)
        require(role in ("exact", "approx-search-start"), f"Invalid coordinate role: {key}")
        require((rec["kind"] == "fixed") == (role == "exact"), f"False spawn precision: {key}")
    else:
        require(role is None, f"Missing coordinates: {key}")
    if rec["kind"] == "distributed":
        require(rec.get("start"), f"Missing search start: {key}")
    if rec.get("entity"):
        target = db["entities"][rec["entity"]]
        require(target["kind"] == "npc" and target["status"] == "live" and target.get("url"),
                f"Invalid location NPC: {key}")
        check_source(db, target["source"])
    require(rec.get("faction", "both") in ("both", "alliance", "horde"), f"Invalid location faction: {key}")
    return rec


def location_eligible(record, faction):
    return record.get("faction", "both") in ("both", faction)


def validate(g, db):
    def entity(key):
        rec = db["entities"][key]
        require(rec["status"] == "live", f"Unsupported entity: {key}")
        check_source(db, rec["source"])
        for field in rec.get("fields", []):
            if field["status"] == "live":
                check_source(db, field["source"])
        if rec["kind"] == "item":
            tip = rec.get("tooltip", {})
            require(type(rec.get("quality")) is int and 0 <= rec["quality"] <= 7
                    and tip.get("lines") and all(isinstance(line, str) and line for line in tip["lines"])
                    and (tip["sell_copper"] is None or positive(tip["sell_copper"], 0)),
                    f"Incomplete item tooltip: {key}")
            if "max_stack" in tip:
                require(positive(tip["max_stack"]), f"Invalid stack count: {key}")
            if "audit" in tip:
                audit = tip["audit"]
                check_source(db, audit["source"])
                require(audit.get("checked") and audit.get("fields") and audit.get("method"),
                        f"Invalid tooltip evidence: {key}")
            if "output" in tip:
                output = db["entities"][tip["output"]]
                require(output["kind"] == "item" and output["status"] == "live"
                        and output.get("tooltip", {}).get("lines") and output.get("url")
                        and tip.get("reagent_line") and output["name"] not in tip["lines"]
                        and "output" not in output["tooltip"], f"Invalid recipe output: {key}")
                entity(tip["output"])
        if rec["url"]:
            require(
                re.fullmatch(
                    r"https://www\.wowhead\.com/forever/(item|spell|npc|quest|object)="
                    + str(rec["game_id"])
                    + r"/[a-z0-9-]+",
                    rec["url"],
                ),
                f"Entity URL: {key}",
            )
        return rec

    require(
        KEY.fullmatch(g["id"]) and g["edition"] == "WoW: Forever",
        "Invalid guide identity",
    )
    require(
        g["status"] in ("review draft", "review candidate"), "Invalid editorial state"
    )
    theme = g["theme"]
    require(set(theme) == set(THEME_ROLES), "Invalid theme roles")
    for role in THEME_ROLES:
        require(theme[role] in db["themes"][role], f"Unknown {role} theme")
    for role in ("class", "race"):
        eligible = g["scope"][role]
        require(
            not eligible or theme[role] in (eligible, "general"),
            f"Incompatible {role} theme",
        )
    faction = g["scope"]["faction"]
    require(faction in ("alliance", "horde", "both", "neutral"), "Invalid audience")
    require(theme["faction"] in ("neutral", faction), "Incompatible faction frame")
    race_faction = db["themes"]["race"][theme["race"]].get("faction")
    require(
        not race_faction or faction in (race_faction, "both"),
        "Incompatible race ornament",
    )
    require(len(g["quick"]) > 0 and len(g["sections"]) > 0, "Empty guide")
    anchors = {s["id"] for s in g["sections"]} | {"sources", "guide-top"}
    if "chapters" in g:
        anchors.update("chapter-" + ids[0] for _, _, ids in g["chapters"] if ids)
    for target, label in JUMP_TOKEN.findall(json.dumps(g, ensure_ascii=False)):
        require(target in anchors and label.strip(), f"Invalid internal jump: {target}")
    for reference in TOKEN.findall(json.dumps(g)):
        entity(reference)
    # Mapped acquisition references are explicit guide choices, not inferred from names.
    for key, locations in g.get("location_refs", {}).items():
        entity(key)
        require(locations and len(set(locations)) == len(locations), "Invalid location mapping")
        for location in locations:
            record = check_location(db, location)
            require(faction == "both" or location_eligible(record, faction), "Ineligible location")
    for location in LOCATION_TOKEN.findall(json.dumps(g.get("quick", []))):
        require(location_eligible(check_location(db, location), faction), "Ineligible quick-reference location")
    for source in g["sources"]:
        check_source(db, source)
    sections = set()
    shopping = {
        (s.get("faction", faction), r["item"])
        for s in g["sections"]
        if s["type"] == "shopping"
        for r in s["rows"]
        if r["group"] == "Required"
    }
    routes = {s["skill"] for s in g["sections"] if s["type"] == "route"}
    require(routes == set(g["scope"].get("skills", {})), "Missing scoped progression")
    require(
        set(g["required_sections"]) <= {s["id"] for s in g["sections"]},
        "Missing required section",
    )
    for section in g["sections"]:
        sid = section["id"]
        require(
            KEY.fullmatch(sid) and sid not in sections | {"sources", "guide-top", "guide-nav"},
            f"Invalid or duplicate section: {sid}",
        )
        sections.add(sid)
        check_source(db, section["source"])
        kind = section["type"]
        route_faction = section.get("faction", faction)
        require(
            route_faction == faction or faction in ("neutral", "both"),
            "Ineligible faction route",
        )
        for location in LOCATION_TOKEN.findall(json.dumps(section)):
            require(location_eligible(check_location(db, location), route_faction), "Ineligible section location")
        if kind == "route":
            route_start, route_end = g["scope"]["skills"][section["skill"]]
            current = route_start
            for row in section["rows"]:
                require(
                    row["start"] == current
                    and positive(row["end"])
                    and row["end"] > current,
                    f"Route gap: {sid}",
                )
                current = row["end"]
                require(
                    all(
                        (route_faction, key) in shopping or ("both", key) in shopping
                        for key in row.get("requires", [])
                    ),
                    f"Missing mandatory supply: {sid}",
                )
                if "entity" in row:
                    key = row["entity"]
                    entity(key)
                    facts = db["recipes"].get(key) or db["nodes"].get(key)
                    if facts:
                        check_source(db, facts["source"])
                        thresholds = facts["thresholds"]
                        known = [v for v in thresholds if v is not None]
                        require(len(thresholds) == 4 and known and all(positive(v) for v in known)
                                and thresholds == sorted(known) + [None] * (4 - len(known)), "Invalid skill thresholds")
                        low, _, _, grey = thresholds
                        require(
                            row["start"] >= low and (grey is None or current <= grey),
                            f"Unusable route: {key}",
                        )
                for alternative in row.get("alternatives", []):
                    entity(alternative)
                    require(alternative in db["nodes"], "Invalid route alternative")
                    facts = db["nodes"][alternative]
                    check_source(db, facts["source"])
                    thresholds = facts["thresholds"]
                    known = [v for v in thresholds if v is not None]
                    require(len(thresholds) == 4 and known and all(positive(v) for v in known)
                            and thresholds == sorted(known) + [None] * (4 - len(known)), "Invalid skill thresholds")
                if "estimate" in row:
                    require(positive(row["estimate"]), "Invalid craft estimate")
                    check_source(db, section["estimateSource"])
            require(current == route_end, f"Incomplete route: {sid}")
        elif kind == "shopping":
            checked = set()
            groups = section.get("groups", [])
            purposes = {group["id"] for group in groups}
            require(len(purposes) == len(groups), "Duplicate shopping group")
            for row in section["rows"]:
                key = row["item"]
                entity(key)
                require(
                    key not in checked
                    and positive(row["quantity"])
                    and row["group"] in ("Required", "Optional"),
                    "Invalid checklist row",
                )
                checked.add(key)
                offer_id = row.get("offer", key)
                offer = db["offers"].get(offer_id)
                require(
                    "offer" not in row or offer is not None, "Missing selected offer"
                )
                if row.get("class_relevant"):
                    require(g["scope"].get("class") and row["class_relevant"].lower() == g["scope"]["class"].lower(),
                            "Invalid class relevance")
                if groups:
                    require(row.get("purpose") in purposes, "Unknown shopping group")
                    require(not offer or row.get("budget") in section["budget_labels"], "Unknown budget category")
                if offer:
                    check_source(db, offer["source"])
                    require(
                        offer["entity"] == key
                        and offer["status"] == "live"
                        and offer["currency"] == "copper"
                        and positive(offer["base_copper"], 0)
                        and positive(offer["pack"])
                        and offer["faction"] in ("both", route_faction),
                        f"Invalid offer: {key}",
                    )
                    coords = offer["coordinates"]
                    if coords is not None:
                        check_coordinates(coords, key)
                    check_source(db, offer["faction_source"])
                    require(offer["vendor"] and offer["location"], "Missing seller location")
                    if offer["policy"]:
                        policy = db["policies"][offer["policy"]]
                        check_source(db, policy["source"])
                        check_source(db, policy["corroboration"])
                        check_source(db, offer["faction_source"])
                        require(offer["kind"] == policy["kind"] and offer["reputation_faction"]
                                and policy.get("base_standings") and policy.get("standing")
                                and type(policy["basis_points"]) is int
                                and 0 < policy["basis_points"] < 10000,
                                "Invalid standing price")
        elif kind == "table":
            require(
                section["rows"]
                and all(len(r) == len(section["headers"]) for r in section["rows"]),
                "Ragged table",
            )
        elif kind in ("thresholds", "ranks"):
            for key in section["items"]:
                rec = entity(key)
                if kind == "ranks":
                    rank = rec["rank"]
                    check_source(db, rank["source"])
                    require(
                        positive(rank["skill"], 0) and rank["cap"] > rank["skill"],
                        "Invalid rank",
                    )
                else:
                    facts = (db["recipes"] | db["nodes"])[key]
                    check_source(db, facts["source"])
                    thresholds = facts["thresholds"]
                    known = [v for v in thresholds if v is not None]
                    require(
                        len(thresholds) == 4
                        and known
                        and all(positive(v) for v in known)
                        and thresholds == sorted(known) + [None] * (4 - len(known)),
                        "Invalid skill thresholds",
                    )
                    if key in db["recipes"]:
                        entity(facts["learn"])
                        entity(facts["output"])
                        require(
                            facts["output_quantity"] is None
                            or positive(facts["output_quantity"]),
                            "Invalid output quantity",
                        )
                        for ingredient, qty in facts["ingredients"].items():
                            entity(ingredient)
                            require(positive(qty), "Invalid reagent quantity")
        elif kind == "cards":
            for _, token, _ in section["rows"]:
                require(TOKEN.fullmatch(token) and "food_bonus" in entity(token[2:-2]), "Missing food bonus")
        elif kind == "buff-chart":
            require(all(entity(key)["food_bonus"]["stat"] == "Spell Damage" for key in section["items"]), "Mixed chart units")
        elif kind == "quest-checklist":
            keys = [key for _, _, tasks in section["lists"] for key, _, _ in tasks]
            require(keys and len(set(keys)) == len(keys) and all(KEY.fullmatch(k) for k in keys),
                    "Invalid or duplicate quest step")
            require(all(title and tasks and all(task.strip() for _, task, _ in tasks)
                        for title, _, tasks in section["lists"]), "Empty quest objective")
        elif kind == "calculator":
            require(
                section["inputs"]
                and all(
                    label.strip() and all(type(v) is int for v in (low, high, initial))
                    and 0 <= low <= initial <= high
                    for label, low, high, initial in section["inputs"]
                ),
                "Invalid calculator range",
            )
        else:
            raise ValueError(f"Unknown component: {kind}")
        for note in section.get("notes", []):
            require(
                "[[" + note["target"] + "]]" in json.dumps(section.get("rows", [])),
                "Dangling evidence note",
            )
            require(
                note["field"]
                and note["status"] == "reviewed"
                and note["impact"] == "non-blocking",
                "Unreviewed note",
            )
            check_source(db, note["source"])


def table(headers, rows):
    head = "".join(f'<th scope="col">{escape(h)}</th>' for h in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{value}</td>" for value in row) + "</tr>" for row in rows
    )
    return f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


class Renderer:
    def __init__(self, guide, database):
        self.g = guide
        self.db = database
        self.counter = 0
        self.notes = {}
        self.route_faction = guide["scope"]["faction"]

    def preview(self, symbol, label, title, body, style):
        self.counter += 1
        ident = f"preview-{self.counter}"
        return (
            f'<details class="preview {style}"><summary aria-label="{escape(label)}" aria-controls="{ident}">'
            f'{symbol}</summary><div class="bubble" id="{ident}"><strong>{escape(title)}</strong>{body}'
            '<button class="close only-js" type="button">Close</button></div></details>'
        )

    def item_body(self, rec):
        tip = rec["tooltip"]
        lines = []
        for line in tip["lines"]:
            if " | " in line:
                left, right = line.split(" | ", 1)
                lines.append(f'<div class="item-pair"><span>{escape(left)}</span><span>{escape(right)}</span></div>')
                continue
            style = "item-effect" if line.startswith(("Use:", "Equip:", "Chance on hit:")) else ""
            if line.startswith(('"', "Item Level ")):
                style = "item-gold"
            lines.append(f'<div class="{style}">{escape(line)}</div>')
        if "max_stack" in tip:
            lines.append(f'<div class="item-stack">Max Stack: {tip["max_stack"]}</div>')
        copper = tip["sell_copper"]
        if copper is not None:
            coins = "".join(f'<span class="currency-{unit}">{amount}<i aria-label="{unit}"></i></span>'
                            for amount, unit in [(copper // 10000, "gold"), (copper // 100 % 100, "silver"),
                                                 (copper % 100, "copper")] if amount)
            if not coins:
                coins = money_markup(0)
            lines.append(f'<div class="item-sell">Sell Price: {coins}</div>')
        return "".join(lines)

    def item(self, rec):
        self.counter += 1
        ident = f"item-{self.counter}"
        name = escape(rec["name"])
        tip = rec["tooltip"]
        body = self.item_body(rec)
        if tip.get("output"):
            output = self.db["entities"][tip["output"]]
            body += (f'<div class="item-output quality-{output["quality"]}"><strong>{escape(output["name"])}</strong>'
                     f'{self.item_body(output)}'
                     f'<a class="output-source" href="{url(output["url"])}">Wowhead · crafted item</a></div>'
                     f'<div class="item-reagents">{escape(tip["reagent_line"])}</div>')
        return (f'<details class="preview item quality-{rec["quality"]}"><summary aria-controls="{ident}">[{name}]</summary>'
                f'<div class="bubble" id="{ident}"><strong>{name}</strong>{body}'
                f'<a class="item-source" href="{url(rec["url"])}">Wowhead</a></div></details>')

    def location_preview(self, title, area, body, source, label=None):
        pin = '<svg aria-hidden="true" width="14" height="16" viewBox="0 0 16 18"><path d="M8 1a5.5 5.5 0 0 0-5.5 5.5C2.5 10.1 8 16.5 8 16.5s5.5-6.4 5.5-10A5.5 5.5 0 0 0 8 1Z" fill="none" stroke="currentColor"/><circle cx="8" cy="6.5" r="1.8" fill="currentColor"/></svg>'
        visible = pin if label is None else pin + " " + escape(label)
        return self.preview(visible, "Location: " + title, title,
                            f'<p class="location-area">{escape(area)}</p>{body}'
                            f'<a href="{url(source)}">Location reference ↗</a>', "location")

    def location(self, key, named=False):
        rec = check_location(self.db, key)
        body = ""
        if rec.get("start"):
            body += f'<p><b>Search start:</b> {escape(rec["start"])}</p>'
        if rec.get("coordinates") is not None:
            x, y = rec["coordinates"]
            label = "Coordinates" if rec["coordinate_role"] == "exact" else "Approx. search start"
            body += f'<p><b>{label}:</b> ({x:g}, {y:g})</p>'
        if rec.get("route"):
            body += f'<p>{escape(rec["route"])}</p>'
        if rec["kind"] == "distributed":
            body += '<p class="sub">Distributed targets; not a guaranteed spawn point.</p>'
        source = (self.db["entities"][rec["entity"]]["url"] if rec.get("entity")
                  else self.db["sources"][rec["source"]]["url"])
        return self.location_preview(rec["name"], rec["area"], body, source,
                                     rec["name"] if named else None)

    def offer_location(self, offer, named=False):
        area = offer["location"]
        label = offer["vendor"] + " · " + area
        body = ""
        if offer.get("coordinates") is not None:
            x, y = offer["coordinates"]
            body += f'<p><b>Coordinates:</b> ({x:g}, {y:g})</p>'
        if offer.get("pack", 1) != 1:
            body += f'<p>Pack of {offer["pack"]}</p>'
        source = self.db["sources"][offer["faction_source"]]["url"]
        return self.location_preview(offer["vendor"], area, body, source, label if named else None)

    def acquisition(self, key):
        explicit = self.g.get("location_refs", {}).get(key, [])
        locations = [self.location(ref) for ref in explicit
                     if location_eligible(self.db["locations"][ref], self.route_faction)]
        # A named shopping offer is not a claim that every faction can use the seller.
        offers = [offer for offer in self.db["offers"].values()
                  if offer["entity"] == key and offer["status"] == "live"
                  and offer["faction"] in ("both", self.route_faction)]
        if offers and not locations:
            locations.append(self.offer_location(offers[0]))
        return "".join(locations)

    def entity(self, key, acquisition=True):
        rec = self.db["entities"][key]
        location = self.acquisition(key) if acquisition else ""
        if rec["kind"] == "item":
            return self.item(rec) + location
        name = escape(rec["name"])
        source = rec["url"] or self.db["sources"][rec["source"]]["url"]
        body = f'<p>{escape(rec["description"])}</p><a href="{url(source)}">Open reference ↗</a>'
        facts = "".join(
            "<li>"
            + escape(field["label"])
            + " <b>"
            + escape(str(field["value"]))
            + "</b></li>"
            for field in rec.get("fields", [])
            if field["status"] == "live"
        )
        if facts:
            body = "<ul>" + facts + "</ul>" + body
        return self.preview(
            name + ' <span class="named-info-icon" aria-hidden="true">ⓘ</span>',
            "Preview " + rec["name"], rec["name"], body, "info named-info"
        ) + location

    def prose(self, value):
        def expand(match):
            key = match[1]
            markup = self.entity(key)
            note = self.notes.get(key)
            if note:
                link = url(self.db["sources"][note["source"]]["url"])
                markup += self.preview(
                    "!",
                    "Evidence note: " + note["field"],
                    note["field"],
                    "<p>"
                    + escape(note["body"])
                    + '</p><a href="'
                    + link
                    + '">Source ↗</a>',
                    "note",
                )
            return markup

        text = escape(value)
        # Semantic stat colors apply to every guide, independently of class.
        stat_pattern = r"\+\d+(?:\.\d+)?%? (?:" + "|".join(
            re.escape(stat) for stat in sorted(STAT_STYLES, key=len, reverse=True)
        ) + r")\b"
        text = re.sub(stat_pattern, lambda m: f'<b class="stat-{STAT_STYLES[m[0].split(" ", 1)[1]]}">{m[0]}</b>', text)
        text = JUMP_TOKEN.sub(lambda m: f'<a class="internal-jump" href="#{m[1]}">{m[2]}</a>', text)
        text = LOCATION_TOKEN.sub(lambda m: self.location(m[1], named=True), text)
        return TOKEN.sub(expand, text)

    def shopping(self, s):
        groups = s.get("groups", [])
        group_specs = {group["id"]: group for group in groups}
        order = [group["id"] for group in groups] or [""]
        by_scope = {"Required": {}, "Optional": {}}
        budget = {"Required": {}, "Optional": {}}
        for row in s["rows"]:
            key, qty, group = row["item"], row["quantity"], row["group"]
            rec = self.db["entities"][key]
            name = rec["name"]
            offer = self.db["offers"].get(row.get("offer", key))
            subtotal = None
            location = escape(rec["description"])
            cost = '<span aria-label="Self-gathered; no vendor purchase">—</span>'
            if offer:
                pack, base = offer["pack"], offer["base_copper"]
                subtotal = ((qty + pack - 1) // pack) * base
                default_label = "Training fees" if offer["kind"] == "trainer" else "Vendor purchases"
                label = row.get("budget", default_label)
                budget[group][label] = budget[group].get(label, 0) + subtotal
                location = self.offer_location(offer, named=True)
                policy = self.db["policies"][offer["policy"]] if offer["policy"] else None
                base_label = policy["base_standings"] if policy else "Base"
                prices = f'<li>{escape(base_label)} <b>{money_markup(base)}</b></li>'
                if policy:
                    numerator = base * (10000 - policy["basis_points"])
                    price, fraction = divmod(numerator, 10000)
                    value = ("≈ " if fraction or policy.get("approximate") else "") + money_markup(price + int(fraction >= 5000))
                    prices += f'<li>{escape(policy["standing"])} <b>{value}</b></li>'
                heading = "Training fee" if offer["kind"] == "trainer" else "Vendor Price"
                faction = offer["reputation_faction"]
                if faction:
                    heading += " · " + faction
                cost = self.preview("●", heading + ": " + name, heading,
                                    "<ul>" + prices + "</ul>", "coin")
                if policy and policy.get("approximate"):
                    source = self.db["sources"][policy["source"]]["url"]
                    cost += self.preview("!", "Evidence note: profession training discount",
                                         "Profession rank fee",
                                         '<p>Honored price is projected from the reported Forever training discount; exact rank purchase not confirmed.</p>'
                                         f'<a href="{url(source)}">Source ↗</a>', "note")
            tracking = f' data-value="{subtotal if subtotal is not None else ""}" data-required="{int(group == "Required")}"'
            check = (f'<input type="checkbox" data-key="{s["id"]}/{key}" data-copy="{qty} × {escape(name)}" '
                     f'aria-label="Collected {escape(name)}"{tracking}>')
            skill = row.get("skill_label", "")
            if not skill and rec.get("rank"):
                rank = rec["rank"]["skill"]
                skill = str(rank) if rank else "Start"
            if not skill:
                for line in rec.get("tooltip", {}).get("lines", []):
                    requirement = re.fullmatch(r"Requires (Cooking|Fishing|Mining) \((\d+)\)", line)
                    if requirement:
                        skill = f"{requirement[1]} {requirement[2]}"
                        break
            if not skill:
                skill = row.get("use", "—")
            label = (f'<span class="qty">{qty} × </span>' if qty != 1 else "") + self.entity(key, acquisition=False)
            if rec.get("binding"):
                label += f'<div class="sub">{escape(rec["binding"])}</div>'
            if row.get("class_relevant"):
                label = (f'<div class="class-relevant">{label}<small>{escape(row["class_relevant"])} appropriate</small></div>')
            purpose = row.get("purpose", "") if groups else ""
            by_scope[group].setdefault(purpose, []).append(
                [check, label, escape(skill or "—"), location, cost]
            )
        required = sum(budget["Required"].values())
        optional = sum(budget["Optional"].values())
        full = required + optional
        overview = []
        for scope, label, total in [("required", "Required", required), ("optional", "Optional", optional), ("all", "All supplies", full)]:
            count = sum(len(rows) for rows in by_scope[scope.title()].values()) if scope != "all" else len(s["rows"])
            overview.append(f'<tr data-budget-scope="{scope}"><td>{label}</td><td><span data-count>0/{count}</span></td>'
                            f'<td><span data-remaining>{money_markup(total)}</span></td>'
                            f'<td>{money_markup(total)}<span data-checked hidden></span></td></tr>')
        parts = ['<h3>Budget at base prices</h3><div class="check-progress budget-summary">',
                 self.compact_table(["Scope", "Have", "Remaining", "Base total"], "".join(overview), [35,16,24,25], "budget-table"),
                 '</div><p class="fine">Vendor-only totals at base prices; gathered supplies count toward progress, not cost.</p>']
        for scope in ("Required", "Optional"):
            if not by_scope[scope]:
                continue
            parts.append(f'<div class="shopping-scope" data-shopping-scope="{scope.lower()}"><h3>{scope}</h3>')
            body = []
            for purpose in order:
                rows = by_scope[scope].get(purpose)
                if not rows:
                    continue
                spec = group_specs.get(purpose)
                if spec:
                    heading = spec["title"] + (" — " + spec["subtitle"] if spec["subtitle"] else "")
                    body.append(f'<tr class="group-row"><th colspan="5" scope="rowgroup">{escape(heading)}</th></tr>')
                body.extend(self.compact_row(row, ["have","supply","skill","seller","price"], ["Have","Supply","Skill / use","Source","Price"], "shop-row") for row in rows)
            parts.append(self.compact_table(["Have","Supply","Skill / use","Seller · location","Price"], "".join(body), [5,36,18,34,7], "shop-table"))
            parts.append("</div>")
        parts.append('<div class="tools only-js"><button data-action="copy">Copy remaining</button>'
                     '<button data-action="reset">Reset checklist</button><output aria-live="polite"></output></div>')
        return "".join(parts)

    def compact_table(self, headers, body, widths, style, chart_header=None):
        columns = "".join(f'<col style="width:{w}%">' for w in widths)
        head = "".join(f'<th scope="col">{escape(h)}{self.skill_axis() if i == chart_header else ""}</th>' for i,h in enumerate(headers))
        return f'<div class="scroll compact-scroll"><table class="{style}"><colgroup>{columns}</colgroup><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'

    def compact_row(self, cells, classes, labels, style=""):
        return f'<tr class="{style}">' + "".join(f'<td class="{cls}" data-label="{escape(label)}">{cell}</td>' for cell,cls,label in zip(cells,classes,labels)) + "</tr>"

    def skill_percent(self, n):
        low, high = self.g["range"]
        return 100 * (n-low)/(high-low)

    def skill_ticks(self):
        low, high = self.g["range"]
        return [low] + [int(low+(high-low)*i/4) for i in range(1,4)] + [high]

    def skill_axis(self):
        ticks = self.skill_ticks()
        return '<div class="skill-axis" aria-hidden="true">' + "".join(f'<span style="left:{self.skill_percent(n):.6f}%">{n}</span>' for n in ticks) + "</div>"

    def skill_grid(self):
        return "".join(f'<i class="skill-gridline" style="left:{self.skill_percent(n):.6f}%"></i>' for n in self.skill_ticks()[1:-1])

    def skill_plot(self, values):
        colors = ("#E99A4C","#E2C75B","#68B77D","#7E8998")
        names = ("Orange","Yellow","Green","Grey")
        low, high = self.g["range"]
        segments, labels, outside, description = [], [], [], []
        for i,(v,name,color) in enumerate(zip(values,names,colors)):
            if v is None:
                description.append(name + " unlisted")
                outside.append(name + " unlisted")
                continue
            description.append(f"{name} begins at {v}")
            if v > high:
                outside.append(f"Beyond {high}: {name} {v}")
                continue
            next_value = values[i+1] if i<3 else high
            end = min(high,next_value) if next_value is not None else v
            pos = max(0,self.skill_percent(v))
            width = max(0,self.skill_percent(end)-pos)
            if width:
                segments.append(f'<i class="skill-segment" style="left:{pos:.6f}%;width:{width:.6f}%;background:{color}"></i>')
            if v >= low:
                edge = " first" if v==low else " last" if v==high else ""
                labels.append(f'<span class="boundary lane-{i%2}{edge}" style="left:{pos:.6f}%;color:{color}">{v}</span>')
        foot = '<div class="beyond-cap">' + escape("; ".join(outside)) + '</div>' if outside else ""
        return (f'<div class="mobile-axis">{self.skill_axis()}</div><div class="skill-plot" role="img" aria-label="{escape(", ".join(description))}">'
                f'<div class="skill-track">{self.skill_grid()}{"".join(segments)}</div><div class="skill-boundaries">{"".join(labels)}</div>{foot}</div>')

    def skill_legend(self):
        return ('<p class="fine">' + "".join(f'<span class="skill-key"><i style="background:{c}"></i>{label}</span>' for c,label in zip(("#E99A4C","#E2C75B","#68B77D","#7E8998"),("Orange","Yellow","Green","Grey")))
                + ' <span class="key-explain">Numbers mark the start of each difficulty; unfilled = not yet learnable or unlisted.</span></p>')

    def range_plot(self, start, end):
        return (f'<div class="mobile-axis">{self.skill_axis()}</div><div class="fishing-range-label">{start}–{end}</div>'
                f'<div class="skill-track fishing-track" role="img" aria-label="Skill stage {start}–{end}">{self.skill_grid()}'
                f'<i class="skill-segment fishing-segment" style="left:{self.skill_percent(start):.6f}%;width:{self.skill_percent(end)-self.skill_percent(start):.6f}%"></i></div>')

    def compact_route(self, s):
        rows = []
        if s["skill"] == "Cooking" and all("estimate" in row for row in s["rows"]):
            for row in s["rows"]:
                recipe = self.db["recipes"][row["entity"]]
                rec = self.db["entities"][recipe["output"]]
                bonus = rec.get("food_bonus")
                food = self.entity(recipe["output"], acquisition=False)
                if bonus:
                    food += '<div class="buff">' + self.prose("+" + str(bonus["value"]) + " " + bonus["stat"]) + '</div>'
                materials = "".join(f'<div class="material-line">~{qty*row["estimate"]} × {self.entity(key, acquisition=False)}</div>' for key,qty in recipe["ingredients"].items())
                area = self.prose(row.get("compact_area",row["action"]))
                rows.append(self.compact_row([f'{row["start"]}–{row["end"]}',food,materials,self.skill_plot(recipe["thresholds"]),area],
                           ["range","food","materials","difficulty","area"],["Cooking","Food","Materials","Thresholds","Fishing area"]))
            return self.compact_table(["Cooking","Food / buff","Estimated materials","Recipe difficulty","Fishing area"],"".join(rows),[9,23,23,30,15],"cooking-table",3)+self.skill_legend()
        if s["skill"] == "Fishing":
            for row in s["rows"]:
                retain = "<br>".join(self.prose(v) for v in row.get("retain",[]))
                rows.append(self.compact_row([self.range_plot(row["start"],row["end"]),self.prose(row.get("label","")),retain or "—",self.prose(row.get("compact_action",row["action"]))],
                            ["range","area","retain","action"],["Fishing skill","Location","Retain","Requirements / action"]))
            return self.compact_table(["Fishing skill","Location","Retain","Requirements / action"],"".join(rows),[24,23,23,30],"fishing-table",0)
        # Gathering routes use the same proportional difficulty chart, with
        # alternative nodes explicitly attached to the relevant stage.
        for row in s["rows"]:
            targets = [row["entity"], *row.get("alternatives",[])] if "entity" in row else []
            nodes = []
            for k in targets:
                name = self.entity(k)
                plot = self.skill_plot(self.db["nodes"][k]["thresholds"]) if k in self.db["nodes"] else self.range_plot(row["start"],row["end"])
                nodes.append(f'<div class="node-line"><div class="node-name">{name}</div>{plot}</div>')
            target = "".join(nodes) or self.prose(row["label"])
            rows.append(self.compact_row([f'{row["start"]}–{row["end"]}',target,self.prose(row["action"])],
                        ["range","target","action"],[s["skill"],"Target & difficulty","Field instructions"]))
        return self.compact_table([s["skill"],"Target & difficulty","Field instructions"],"".join(rows),[10,50,40],"gathering-table",1)+self.skill_legend()

    def component(self, s):
        kind = s["type"]
        if kind == "cards":
            cards = []
            for label, token, detail in s["rows"]:
                bonus = self.db["entities"][token[2:-2]]["food_bonus"]
                cards.append(f'<div class="food-card"><small>{escape(label)}</small><h4>{self.prose(token)}</h4>'
                             f'<div class="food-value">{self.prose("+" + str(bonus["value"]) + " " + bonus["stat"])}</div>'
                             f'<small>{escape(detail)}</small></div>')
            return '<div class="card-grid">' + "".join(cards) + '</div>'
        if kind == "buff-chart":
            values = [self.db["entities"][key]["food_bonus"]["value"] for key in s["items"]]
            rows = [f'<div class="bar-row">{self.entity(key)}<span class="bar-track"><i style="width:{100 * value / max(values):.2f}%"></i></span>'
                    f'<b>+{value}</b></div>' for key, value in zip(s["items"], values)]
            return '<div class="buff-chart">' + "".join(rows) + '</div>'
        if kind == "quest-checklist":
            cards = []
            for title, instruction, tasks in s["lists"]:
                checks = "".join(f'<label class="quest-objective"><input type="checkbox" data-quest="{escape(key)}" data-task="{escape(task)}">'
                                 f'<span><span class="quest-task">{escape(task)}</span><small>{escape(location)}</small></span></label>'
                                 for key, task, location in tasks)
                cards.append(f'<div class="food-card quest-list" data-quest-list><h4>{escape(title)}</h4>'
                             f'<p>{self.prose(instruction)}</p>'
                             f'<div class="quest-progress only-js"><output aria-live="polite">0/{len(tasks)} complete</output>'
                             f'<progress max="{len(tasks)}" value="0" aria-label="{escape(title)} progress"></progress></div>'
                             f'{checks}<div class="quest-controls only-js"><button type="button" data-quest-reset>Reset quest</button>'
                             f'<small data-quest-status aria-live="polite"></small></div></div>')
            return '<div class="quest-grid">' + "".join(cards) + '</div>'
        if kind == "shopping":
            return self.shopping(s)
        if kind == "table":
            if s["id"] == "ranks" and len(s["headers"]) == 3:
                return self.compact_table(s["headers"], "".join(self.compact_row([self.prose(v) for v in row], ["when","where","action"],s["headers"]) for row in s["rows"]), [22,38,40], "ranks-table")
            return table(
                s["headers"], [[self.prose(cell) for cell in row] for row in s["rows"]]
            )
        if kind == "route":
            return self.compact_route(s)
        if kind == "ranks":
            rows = []
            for key in s["items"]:
                rank = self.db["entities"][key]["rank"]
                rows.append(
                    [
                        self.entity(key),
                        str(rank["skill"]) if rank["skill"] else "Start",
                        str(rank["cap"]),
                    ]
                )
            return table(["Rank", "Base skill", "New cap"], rows)
        if kind == "thresholds":
            rows = []
            for key in s["items"]:
                values = (self.db["recipes"] | self.db["nodes"])[key]["thresholds"]
                chart = ""
                if all(v is not None for v in values):
                    cap = self.g["range"][1]
                    ends = values[1:] + [cap + 1]
                    bars = "".join(
                        f'<i class="band band{i}" style="left:{100 * min(start, cap + 1) / (cap + 1):.2f}%;width:{100 * max(0, min(end, cap + 1) - start) / (cap + 1):.2f}%"></i>'
                        for i, (start, end) in enumerate(zip(values, ends))
                    )
                    chart = f'<div class="bands" aria-hidden="true">{bars}</div>'
                rows.append(
                    [self.entity(key) + chart]
                    + [
                        f'<span class="d{i}">{v if v is not None else "—"}</span>'
                        for i, v in enumerate(values)
                    ]
                )
            return (
                "<p>Numbers mark the skill where each difficulty begins. Grey gives no skill-ups. A dash means the boundary is unlisted.</p>"
                + table(["Target", *DIFFICULTY], rows)
            )
        fields = "".join(
            f'<label>{escape(label)}<input type="number" min="{lo}" max="{hi}" step="1" value="{v}" data-field="{escape(label)}" required></label>'
            for label, lo, hi, v in s["inputs"]
        )
        return (
            "<p>"
            + escape(s["formula"])
            + '</p><div class="calc only-js" data-result="'
            + escape(s["result_label"])
            + '">'
            + fields
            + '<output aria-live="polite"></output>'
            + '<button type="button" data-calc-reset>Reset calculator</button>'
            + '<small data-calc-status aria-live="polite"></small></div>'
            + '<noscript><p>Manual calculation: use the formula above. '
            + 'Default inputs: ' + '; '.join(f'{escape(label)} {v} ({lo}–{hi})' for label, lo, hi, v in s["inputs"])
            + '. Default result: ' + str(sum(v for _, _, _, v in s["inputs"])) + '.</p></noscript>'
        )

    def render(self):
        g = self.g
        sections = []
        for s in g["sections"]:
            self.route_faction = s.get("faction", g["scope"]["faction"])
            self.notes = {n["target"]: n for n in s.get("notes", [])}
            content = self.component(s)
            if "faction" in s:
                content = (
                    '<p class="eyebrow">'
                    + escape(s["faction"].title())
                    + " route</p>"
                    + content
                )
            intro = (
                '<div class="intro">' + self.prose(s["intro"]) + "</div>"
                if s.get("intro")
                else ""
            )
            component_style = "grouped-shopping" if s["type"] == "shopping" else s["type"]
            sections.append(
                f'<section id="{s["id"]}" tabindex="-1" data-component="{component_style}"><h2>{escape(s["title"])}</h2>{intro}{content}</section>'
            )
        sources = "".join(
            f'<li><a href="{url(self.db["sources"][k]["url"])}">{escape(self.db["sources"][k]["title"])}</a></li>'
            for k in g["sources"]
        )
        nav = "".join(
            f'<a href="#{s["id"]}">{escape(s["title"])}</a>' for s in g["sections"]
        )
        css = (ROOT / "src/themes/guide.css").read_text()
        js = (ROOT / "src/components/guide.js").read_text()
        if any(s["type"] == "shopping" for s in g["sections"]):
            js += (ROOT/"src/components/check-progress.js").read_text()
            css += "\n[data-component=grouped-shopping] h3{font:600 1.5rem Georgia,serif;color:var(--accent);margin:2rem 0 .5rem}[data-component=grouped-shopping] h4{font-size:1.1rem;margin:1rem 0 .3rem}[data-component=grouped-shopping]>.scroll table,.check-progress table{min-width:0}.check-progress th,.check-progress td{padding:.45rem .28rem}"
        title = escape(g["title"])
        if g["id"] == "mage-fishing-cooking":
            css += (ROOT / "src/themes/mage.css").read_text()
            title = "<span>The Mage’s Grimoire</span>" + title
        theme = self.db["themes"]
        tokens = {}
        for role in THEME_ROLES:
            layer = theme[role][g["theme"][role]]["tokens"]
            require(not (tokens.keys() & layer.keys()), f"Overlapping theme token roles: {role}")
            tokens.update(layer)
        # The binding original Mage guide keeps its established palette rather
        # than acquiring generic layer styles on revision.
        css += "\n:root{" + "".join(f"--{k}:{v};" for k, v in tokens.items()) + "}"
        if "chapters" in g:
            by_id = dict(zip((s["id"] for s in g["sections"]), sections))
            chapter_ids = [sid for _, _, ids in g["chapters"] for sid in ids]
            require(sorted(chapter_ids) == sorted(by_id), "Chapters must contain every section exactly once")
            sections = []
            links = []
            for number, (label, heading, ids) in enumerate(g["chapters"], 1):
                anchor = "chapter-" + ids[0]
                links.append(f'<a href="#{anchor}">{escape(label)}</a>')
                blocks = []
                for sid in ids:
                    block = by_id[sid]
                    if sid == ids[0]:
                        block = re.sub(r"<h2>.*?</h2>", "", block, count=1)
                    else:
                        block = block.replace("<h2>", "<h3>").replace("</h2>", "</h3>")
                    blocks.append(block)
                sections.append(f'<article class="chapter" id="{anchor}" tabindex="-1"><h2><span class="rune">{number:02}</span>'
                                f'{escape(heading)}</h2>{"".join(blocks)}</article>')
            nav = "".join(links)
        scope = " · ".join(
            g["scope"][k].title()
            for k in ("faction", "race", "class")
            if g["scope"].get(k)
        )
        self.route_faction = g["scope"]["faction"]
        self.notes = {}
        quick = "".join("<li>" + self.prose(v) + "</li>" for v in g["quick"])
        navigation = (f'<div class="guide-navigation" id="guide-nav"><nav aria-label="Guide sections">'
                      f'{nav}<a href="#sources">Sources & revision</a></nav>'
                      '<a class="return-top" href="#guide-top" aria-label="Return to top">↑ Top</a></div>')
        start = f'<section class="start"><h2>Before you start</h2><p>{escape(g["assumptions"])}</p><ul>{quick}</ul></section>'
        if "chapters" in g:
            start = '<aside class="planning"><b>Planning rule</b> · ' + escape(g["objective"]) + '</aside>'
        if not g.get("show_quick", True):
            start = ""
        css += (ROOT / "src/themes/compact.css").read_text()
        result = (
            f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f"<title>{escape(g['title'])} | Suma’s WoW: Forever Guides</title><style>{css}</style>"
            f'<body data-guide="{g["id"]}"><header id="guide-top" tabindex="-1"><div class="hero">'
            f'<div class="eyebrow">Suma’s WoW: Forever Guides · {scope} · Skill {g["range"][0]}–{g["range"][1]}</div><h1>{title}</h1>'
            f"<p>{escape(g['subtitle'])}</p><small>{escape(g['status'].title())} · v{g['version']} · Sources checked {g['checked']}</small>"
            f'</div></header><main>{navigation}<p class="review-notice">{escape(g["status"].title())} · Gameplay evidence audit outstanding.</p>{start}{"".join(sections)}'
            f'<section id="sources" tabindex="-1"><details class="reference-fold"><summary>Sources & revision</summary><ul class="refs">{sources}</ul><p>v{g["version"]} · {escape(g["revision"])}</p></details></section>'
            f"</main><script>{js}</script></body></html>\n"
        )
        return result.replace('href="https://', 'target="_blank" rel="noopener noreferrer" href="https://')
