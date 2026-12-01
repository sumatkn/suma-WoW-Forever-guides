import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from guide import ROOT, Renderer, data, money, money_markup, read, validate


class GuideContracts(unittest.TestCase):
    def setUp(self):
        self.db = data()
        self.mage = read(ROOT / "guides/professions/mage-fishing-cooking.json")
        self.mining = read(ROOT / "guides/professions/alliance-mining.json")

    def test_routes_share_the_compiler(self):
        for guide in (self.mage, self.mining):
            validate(guide, self.db)
            html = Renderer(guide, self.db).render()
            self.assertEqual(
                html, (ROOT / "dist" / (guide["id"] + ".html")).read_text()
            )
        self.assertNotIn("Fish Bowl", Renderer(self.mining, self.db).render())

    def test_gaps_caps_and_unavailable_supplies(self):
        for mutate in (
            lambda g: g["sections"][1]["rows"].pop(1),
            lambda g: g["sections"][1]["rows"][-1].update(end=299),
            lambda g: g["sections"].pop(1),
            lambda g: g["sections"][0]["rows"].pop(0),
        ):
            g = copy.deepcopy(self.mining)
            mutate(g)
            with self.assertRaises(ValueError):
                validate(g, self.db)

    def test_evidence_projection(self):
        self.db["entities"]["mining-pick"]["fields"].append(
            {
                "label": "unreleased",
                "value": "never-publish-this",
                "status": "planned",
                "source": "missing",
            }
        )
        validate(self.mining, self.db)
        self.assertNotIn("never-publish-this", Renderer(self.mining, self.db).render())
        self.db["offers"]["mining-pick"]["status"] = "planned"
        with self.assertRaises(ValueError):
            validate(self.mining, self.db)

    def test_out_of_order_thresholds(self):
        self.db["nodes"]["copper-vein"]["thresholds"] = [1, 65, 25, 100]
        with self.assertRaises(ValueError):
            validate(self.mining, self.db)

    def test_mixed_scope_and_decorative_layers(self):
        mixed = copy.deepcopy(self.mining)
        mixed["scope"]["faction"] = "both"
        for sec in mixed["sections"]:
            sec["faction"] = "alliance"
        mixed["theme"].update(faction="neutral", race="dwarf")
        validate(mixed, self.db)
        html = Renderer(mixed, self.db).render()
        self.assertIn("Alliance route", html)
        self.assertIn("Goldshire", html)
        mixed["sections"][0]["faction"] = "horde"
        with self.assertRaises(ValueError):
            validate(mixed, self.db)
        self.mage["theme"]["race"] = "forsaken"
        validate(self.mage, self.db)
        self.mage["theme"]["race"] = "dwarf"
        with self.assertRaises(ValueError):
            validate(self.mage, self.db)

    def test_coin_tiers_units_and_currency(self):
        html = Renderer(self.mining, self.db).render()
        self.assertIn("Honored / Revered / Exalted <b>" + money_markup(9), html)
        self.assertIn(money_markup(55520), html)
        self.assertEqual(money(0), "0c")
        self.mage["sections"][0].pop("groups")
        self.mage["sections"][0]["rows"] = [
            {"item": "alterac-swiss", "quantity": 6, "group": "Required"},
            {"item": "giant-egg", "quantity": 12, "group": "Required"},
        ]
        fragment = Renderer(self.mage, self.db).shopping(self.mage["sections"][0])
        self.assertIn("80s", fragment)
        self.assertIn("Pack of 5", fragment)
        self.assertEqual(fragment.count('class="preview coin"'), 1)
        self.assertIn("Honored / Revered / Exalted <b>" + money_markup(3600), fragment)
        self.db["offers"]["mining-pick"]["pack"] = 0
        with self.assertRaises(ValueError):
            validate(self.mining, self.db)

    def test_duplicate_keys_and_exact_entity_links(self):
        self.db["entities"]["mining-pick"]["url"] = (
            "https://www.wowhead.com/classic/item=2901"
        )
        with self.assertRaises(ValueError):
            validate(self.mining, self.db)
        self.mage["sections"][0]["rows"].append(self.mage["sections"][0]["rows"][0])
        with self.assertRaises(ValueError):
            validate(self.mage, self.db)

    def test_mage_reference_design_isolation(self):
        other = copy.deepcopy(self.mage)
        other["id"] = "other-mage-fixture"
        other["title"] = "Different Mage Guide"
        other.pop("chapters", None)
        validate(other, self.db)
        html = Renderer(other, self.db).render()
        self.assertNotIn("The Mage’s Grimoire", html)
        self.assertNotIn("class=\"chapter\"", html)
        self.assertIn("The Mage’s Grimoire", Renderer(self.mage, self.db).render())
        self.assertEqual(Renderer(self.mining, self.db).prose("+10 Strength"), '<b class="stat-str">+10 Strength</b>')

    def test_shopping_required_and_optional_sections(self):
        section = next(s for s in self.mage["sections"] if s["type"] == "shopping")
        validate(self.mage, self.db)
        html = Renderer(self.mage, self.db).shopping(section)
        self.assertLess(html.index("Budget at base prices"), html.index('data-shopping-scope="required"'))
        required, optional = html.split('data-shopping-scope="optional"', 1)
        self.assertIn("Recipe: Spotted Yellowtail", required)
        self.assertNotIn("Recipe: Spotted Yellowtail", optional)
        self.assertIn("Recipe: Nightfin Soup", optional)
        self.assertNotIn("Recipe: Nightfin Soup", required)
        self.assertIn('class="class-relevant"', required)
        self.assertIn('data-budget-scope="optional"', html)
        self.assertEqual(html.count('data-key="pack/recipe-spotted-yellowtail"'), 1)
        self.assertIn("Steamwheedle Port, Tanaris", required)
        self.assertIn("(66.6, 22)", required)

    def test_item_name_and_source_are_distinct(self):
        fragment = Renderer(self.mage, self.db).entity("recipe-spotted-yellowtail")
        self.assertIn("[Recipe: Spotted Yellowtail]</summary>", fragment)
        self.assertIn('class="item-source" href="https://www.wowhead.com/forever/item=13939/recipe-spotted-yellowtail">Wowhead</a>', fragment)

    def test_location_disclosure_and_scope(self):
        renderer = Renderer(self.mage, self.db)
        html = renderer.entity("recipe-spotted-yellowtail")
        self.assertIn('class="preview location"', html)
        self.assertIn("Gikkix", html)
        self.assertIn("Steamwheedle Port, Tanaris", html)
        self.assertIn("(66.6, 22)", html)
        self.assertIn("https://www.wowhead.com/forever/npc=8137/gikkix", html)
        self.assertIn("class=\"item-source\"", html)
        self.assertNotIn("Location reference", renderer.item(self.db["entities"]["recipe-spotted-yellowtail"]))
        self.assertNotIn('class="preview location"', Renderer(self.mining, self.db).entity("fishing-pole"))
        fish = renderer.entity("raw-slitherskin-mackerel")
        self.assertIn("Search start:", fish)
        self.assertIn("not a guaranteed spawn point", fish)
        self.assertIn("Sen’jin Village", fish)
        fragment = Renderer(self.mining, self.db).entity("copper-vein")
        self.assertIn("Goldshire", fragment)
        self.assertIn("Fargodeep Mine", fragment)
        self.assertIn("Search start:", fragment)
        self.assertIn("Coordinates:", Renderer(self.mining, self.db).entity("gelman-stonehand"))
        invalid = copy.deepcopy(self.mining)
        invalid["location_refs"]["copper-vein"] = ["senjin-coast"]
        with self.assertRaises(ValueError):
            validate(invalid, self.db)
        self.db["locations"]["goldshire-copper"]["coordinates"] = [50, 50]
        self.db["locations"]["goldshire-copper"]["coordinate_role"] = "exact"
        with self.assertRaises(ValueError):
            validate(self.mining, self.db)

    def test_currency_denominations(self):
        self.assertEqual(money_markup(0), '<span class="currency-copper">0c</span>')
        self.assertEqual(money_markup(123456), '<span class="currency-gold">12g</span> <span class="currency-silver">34s</span> <span class="currency-copper">56c</span>')
        html = Renderer(self.mage, self.db).render()
        self.assertIn(money_markup(10000), html)
        self.assertIn('class="currency-gold"', html)
        self.assertIn('class="currency-silver"', html)
        self.assertIn('class="currency-copper"', html)

    def test_seller_specific_reputation_coverage(self):
        for guide in (self.mage, self.mining):
            validate(guide, self.db)
            shopping = next(s for s in guide["sections"] if s["type"] == "shopping")
            html = Renderer(guide, self.db).shopping(shopping)
            for row in shopping["rows"]:
                offer = self.db["offers"].get(row.get("offer", row["item"]))
                if not offer:
                    continue
                self.assertTrue(offer["policy"], row["item"])
                policy = self.db["policies"][offer["policy"]]
                heading = "Training fee" if offer["kind"] == "trainer" else "Vendor Price"
                self.assertIn(heading + " · " + offer["reputation_faction"], html)
                self.assertIn(policy["standing"] + " <b>", html)
            self.assertIn("Neutral / Friendly", html)
            self.assertIn("Honored / Revered / Exalted", html)
            self.assertIn("Honored <b>≈ ", html)
            self.assertIn("Evidence note: profession training discount", html)

    def test_approved_theme_library_and_role_isolation(self):
        themes = self.db["themes"]
        self.assertEqual(set(themes["faction"]), {"horde", "alliance", "neutral"})
        self.assertEqual(len(themes["class"]), 10)
        self.assertEqual(len(themes["race"]), 10)
        self.assertEqual(len(themes["subject"]), 6)
        self.assertEqual(themes["race"]["skyborne"]["tokens"]["race-deep"], "#293D50")
        self.assertIsNone(themes["race"]["skyborne"]["faction"])
        self.assertEqual(themes["class"]["shaman"]["tokens"]["class-anchor"], "#0070DE")
        self.assertEqual(themes["subject"]["mining"]["tokens"]["subject-material"], "#64696E")
        for faction in ("horde", "alliance"):
            fixture = copy.deepcopy(self.mining if faction == "alliance" else self.mage)
            fixture["id"] = "skyborne-" + faction + "-fixture"
            fixture.pop("chapters", None)
            fixture["theme"].update(race="skyborne", subject="scarlet-crusade")
            validate(fixture, self.db)
            html = Renderer(fixture, self.db).render()
            self.assertIn("--race-deep:#293D50", html)
            self.assertIn("--race-accent:#B69A60", html)
            self.assertIn("--subject-deep:#301D20", html)
            self.assertIn("--faction-ground:" + themes["faction"][faction]["tokens"]["faction-ground"], html)
            self.assertNotIn("The Mage’s Grimoire", html)
        for role, choices in themes.items():
            expected = None
            for name, rec in choices.items():
                keys = set(rec["tokens"])
                if role == "class":
                    keys.discard("casting-seal")
                if expected is None:
                    expected = keys
                self.assertEqual(keys, expected, (role, name))
        reference = Renderer(self.mage, self.db).render()
        self.assertIn("The Mage’s Grimoire", reference)
        self.assertIn("#0b101b", reference)

    def test_navigation_and_scoped_component_markup(self):
        for guide in (self.mage, self.mining):
            validate(guide, self.db)
            html = Renderer(guide, self.db).render()
            self.assertIn('class="guide-navigation" id="guide-nav"', html)
            self.assertIn('href="#guide-top"', html)
            self.assertIn('id="guide-top"', html)
        html = Renderer(self.mage, self.db).render()
        self.assertIn('href="#artisan">Quest checklist ↓</a>', html)
        self.assertIn('href="#calculator">effective Fishing skill calculator</a>', html)
        self.assertEqual(html.count("data-quest-reset>"), 2)
        self.assertEqual(html.count("data-calc-reset>"), 1)
        self.assertIn('data-task="12 × Giant Egg"', html)
        self.assertIn("Manual calculation:", html)
        invalid = copy.deepcopy(self.mage)
        invalid["quick"].append("[[jump:missing-section|Broken link]]")
        with self.assertRaises(ValueError):
            validate(invalid, self.db)

    def test_audited_recipe_output_is_canonical(self):
        record = self.db["entities"]["recipe-spotted-yellowtail"]
        tooltip = record["tooltip"]
        self.assertEqual(tooltip["output"], "food-spotted-yellowtail")
        self.assertNotIn("Spotted Yellowtail", tooltip["lines"])
        self.assertEqual(self.db["entities"][tooltip["output"]]["tooltip"]["max_stack"], 20)
        self.assertEqual(tooltip["audit"]["source"], "item-audit-recipe-spotted-yellowtail")
        fragment = Renderer(self.mage, self.db).item(record)
        self.assertEqual(fragment.count("Sell Price:"), 2)
        self.assertIn("Max Stack: 20", fragment)
        self.assertLess(fragment.index("Sell Price:"), fragment.index('class="item-output'))
        self.assertIn('class="output-source" href="https://www.wowhead.com/forever/item=6887/spotted-yellowtail"', fragment)
        self.assertIn("Requires Raw Spotted Yellowtail", fragment)
        self.assertIn("Max Stack: 20", Renderer(self.mage, self.db).item(self.db["entities"]["shiny-bauble"]))
        self.assertIn("58.6, 60", Renderer(self.mage, self.db).entity("nat-pagle"))
        self.db["entities"]["recipe-spotted-yellowtail"]["tooltip"]["output"] = "recipe-spotted-yellowtail"
        with self.assertRaises(ValueError):
            validate(self.mage, self.db)

    def test_condensed_layout_contract(self):
        mage = Renderer(self.mage, self.db).render()
        mining = Renderer(self.mining, self.db).render()
        self.assertEqual(mage.count('class="shop-table"'), 2)
        self.assertIn('data-label="Skill / use">Cooking 125</td>', mage)
        self.assertIn('data-label="Skill / use">Cooking 275</td>', mage)
        self.assertIn('data-label="Skill / use">50 · Lv 10</td>', mage)
        self.assertEqual(mage.count('class="cooking-table"'), 1)
        self.assertEqual(mage.count('class="fishing-table"'), 1)
        self.assertNotIn('id="skill" tabindex', mage)
        self.assertNotIn('id="nodes" tabindex', mining)
        self.assertIn('class="gathering-table"', mining)
        self.assertIn('class="preview info named-info"', mage)
        self.assertIn('class="skill-boundaries"', mage)
        self.assertIn('Beyond 300: Grey 305', mage)
        self.assertEqual(Renderer(self.mage, self.db).skill_ticks(), [1,75,150,225,300])
        self.assertNotIn("pointermove", mage)
