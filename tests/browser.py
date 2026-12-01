"""Optional author-side Playwright verification. Files open directly with networking disabled."""

import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def check(context, path, width):
    page = context.new_page()
    page.set_viewport_size({"width": width, "height": 820})
    errors, remote = [], []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on(
        "request",
        lambda req: (
            remote.append(req.url) if req.url.startswith(("https:", "http:")) else None
        ),
    )
    page.goto(path.as_uri())
    assert page.title().endswith("Suma’s WoW: Forever Guides")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert page.evaluate(
        "[...document.querySelectorAll('nav a')].every(a => document.getElementById(a.hash.slice(1)))"
    )
    assert page.evaluate(
        "new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size === document.querySelectorAll('[id]').length"
    )
    # Hover a real item and check that lateral placement leaves subsequent rows reachable.
    item = page.locator(".item").first
    item_trigger = item.locator("summary")
    item_trigger.scroll_into_view_if_needed()
    item_trigger.focus()
    panel = item.locator(".bubble")
    assert item.evaluate("e=>e.open")
    placement = panel.get_attribute("data-placement")
    anchor = item_trigger.bounding_box()
    bounds = panel.bounding_box()
    assert bounds and bounds["x"] >= 0 and bounds["x"] + bounds["width"] <= width + 1
    if placement == "right":
        assert bounds["x"] >= anchor["x"] + anchor["width"]
    elif placement == "left":
        assert bounds["x"] + bounds["width"] <= anchor["x"]
    else:
        assert placement in ("above", "below")
        assert panel.evaluate("e=>getComputedStyle(e).pointerEvents") == "none"
    if width >= 1000:
        assert placement in ("right", "left")
        second = page.locator(".item summary").nth(1)
        second.hover()
        assert second.evaluate("e=>e.parentElement.open")
    page.keyboard.press("Escape")
    item_trigger.click()
    assert item.get_attribute("data-pinned") == "true"
    assert panel.evaluate("e=>getComputedStyle(e).pointerEvents") == "auto"
    assert item.locator(".item-source").is_visible()
    coin = page.locator(".coin").first
    trigger = coin.locator("summary")
    trigger.scroll_into_view_if_needed()
    # Focus another trigger while the item is pinned, without an outside click.
    trigger.focus()
    assert not item.evaluate("e=>e.open")
    assert (
        coin.evaluate("e=>e.open") and trigger.get_attribute("aria-expanded") == "true"
    )
    # A scroll or layout-driven pointer entry at the same coordinates must
    # not override keyboard focus. The browser may schedule that entry later.
    page.wait_for_timeout(300)
    assert coin.evaluate("e=>e.open"), f"Lost focused coin: {path.name} {width}"
    page.keyboard.press("Escape")
    assert not coin.evaluate("e=>e.open")
    if width < 500:
        trigger.tap()
    else:
        trigger.hover()
        assert coin.evaluate("e=>e.open")
        trigger.click()
    box = coin.locator(".bubble").bounding_box()
    assert box and box["x"] >= 0 and box["x"] + box["width"] <= width + 1
    coin.locator(".close").click()
    assert not coin.evaluate("e=>e.open")
    location = page.locator(".location").first
    location_trigger = location.locator("summary")
    location_trigger.scroll_into_view_if_needed()
    location_trigger.focus()
    assert location.evaluate("e=>e.open")
    assert location.locator(".bubble a").get_attribute("href").startswith("https://")
    page.keyboard.press("Escape")
    assert not location.evaluate("e=>e.open")
    if width < 500:
        location_trigger.tap()
    else:
        location_trigger.click()
    assert location.evaluate("e=>e.open")
    bounds = location.locator(".bubble").bounding_box()
    assert bounds and bounds["x"] >= 0 and bounds["x"] + bounds["width"] <= width + 1
    location.locator(".close").click()
    assert not location.evaluate("e=>e.open")
    preview = page.locator(".info summary").first
    preview.click()
    assert (
        page.locator(".info[open] .bubble a")
        .first.get_attribute("href")
        .startswith("https://")
    )
    page.locator("h1").click()
    assert page.locator(".preview[open]").count() == 0
    boxes = page.locator("[data-key]")
    boxes.first.check()
    page.reload()
    assert page.locator(".check-progress [data-remaining] .currency-gold").count() > 0
    checked_unit = "silver" if path.stem == "mage-fishing-cooking" else "copper"
    assert page.locator(f".check-progress [data-checked] .currency-{checked_unit}").count() > 0
    assert page.locator(".currency-gold").first.evaluate("e=>getComputedStyle(e).color") == "rgb(232, 196, 106)"
    assert page.locator(".currency-silver").first.evaluate("e=>getComputedStyle(e).color") == "rgb(196, 205, 215)"
    assert page.locator(".currency-copper").first.evaluate("e=>getComputedStyle(e).color") == "rgb(214, 154, 114)"
    assert boxes.first.is_checked()
    page.evaluate(
        "Object.defineProperty(navigator,'clipboard',{value:undefined,configurable:true})"
    )
    page.locator('[data-action="copy"]').click()
    remaining = page.locator(".tools textarea").input_value()
    assert boxes.first.get_attribute("data-copy") not in remaining.splitlines()
    assert boxes.nth(1).get_attribute("data-copy") in remaining.splitlines()
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator('[data-action="reset"]').click()
    assert not boxes.first.is_checked()
    if path.stem == "mage-fishing-cooking":
        progress = page.locator(".check-progress")
        assert "0/25" in progress.inner_text()
        for key in ["expert-cookbook", "recipe-baked-salmon", "giant-egg"]:
            page.locator(f'[data-key="pack/{key}"]').check()
        page.reload()
        assert progress.locator("[data-count]").all_text_contents() == ["2/15", "3/25"]
        assert progress.locator("[data-checked]").all_text_contents() == ["1g", "3g"]
        assert progress.locator("[data-remaining]").all_text_contents() == ["4g 70s 63c", "10g 92s 83c"]
        page.once("dialog", lambda dialog: dialog.accept())
        page.locator('[data-action="reset"]').click()
        assert "0/25" in progress.inner_text()
    if page.locator(".note").count():
        page.locator(".note summary").first.click()
        assert page.locator(".note[open] a").first.is_visible()
        page.keyboard.press("Escape")
    if page.locator(".calc").count():
        fields = page.locator(".calc input")
        for i, v in enumerate(["150", "5", "75", "8"]):
            fields.nth(i).fill(v)
        assert page.locator(".calc output").inner_text().endswith("238")
        fields.first.fill("301")
        assert "whole number" in page.locator(".calc output").inner_text()
    if page.locator(".calc").count():
        fields = page.locator(".calc input")
        fields.first.fill("150")
        page.reload()
        assert [f.input_value() for f in fields.all()] == ["150", "5", "75", "8"]
        assert page.locator(".calc output").inner_text().endswith("238")
        page.locator("[data-calc-reset]").click()
        assert [f.input_value() for f in fields.all()] == ["1", "0", "0", "0"]
        page.reload()
        assert page.locator(".calc output").inner_text().endswith(": 1")
    if page.locator("[data-quest-list]").count():
        lists = page.locator("[data-quest-list]")
        first, second = lists.nth(0), lists.nth(1)
        first.locator("[data-quest]").first.check()
        second.locator("[data-quest]").first.check()
        page.reload()
        assert first.locator("output").inner_text() == "1/4 complete"
        assert second.locator("output").inner_text() == "1/3 complete"
        page.once("dialog", lambda dialog: dialog.accept())
        first.locator("[data-quest-reset]").click()
        assert first.locator("output").inner_text() == "0/4 complete"
        assert second.locator("output").inner_text() == "1/3 complete"
        page.reload()
        assert not first.locator("[data-quest]").first.is_checked()
        assert second.locator("[data-quest]").first.is_checked()
    nav = page.locator(".guide-navigation")
    nav.locator('nav a[href="#sources"]').click()
    page.wait_for_function("document.querySelector('#sources').getBoundingClientRect().top < innerHeight")
    assert nav.bounding_box()["y"] >= -1
    assert nav.bounding_box()["y"] < 4
    assert page.locator("#sources").bounding_box()["y"] >= nav.bounding_box()["height"] - 1
    nav.locator(".return-top").click()
    page.wait_for_function("window.scrollY < 2")
    page.emulate_media(media="print")
    pdf = page.pdf(format="A4")
    assert pdf.startswith(b"%PDF")
    assert not errors and not remote, (errors, remote)
    page.close()


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH"),
            args=["--disable-gpu", "--no-sandbox"],
        )
        for path in sorted((ROOT / "dist").glob("*.html")):
            for width in [360, 390, 1280]:
                with browser.new_context(offline=True, has_touch=width < 500) as ctx:
                    check(ctx, path, width)
            with browser.new_context(offline=True, java_script_enabled=False, viewport={"width": 390, "height": 820}) as ctx:
                page = ctx.new_page()
                page.goto(path.as_uri())
                page.locator(".coin summary").first.click()
                assert page.locator(".coin[open] li").first.is_visible()
                page.locator(".location summary").first.click()
                assert page.locator(".location[open] .bubble a").first.is_visible()
                assert page.locator("tbody tr").count() > 10
                assert not page.locator(".tools").is_visible()
                if page.locator(".quest-controls").count():
                    assert not page.locator(".quest-controls").first.is_visible()
                if page.locator(".calc").count():
                    assert not page.locator(".calc").is_visible()
                    assert page.locator("noscript").inner_text().startswith("Manual calculation:")
                page.locator('nav a[href="#sources"]').click()
                assert page.evaluate("location.hash") == "#sources"
                page.locator(".return-top").click()
                assert page.evaluate("location.hash") == "#guide-top"
            with browser.new_context(offline=True) as ctx:
                ctx.add_init_script(
                    "Object.defineProperty(window,'localStorage',{get(){throw Error('denied')}})"
                )
                page = ctx.new_page()
                page.goto(path.as_uri())
                page.locator("[data-key]").first.check()
                assert "this visit" in page.locator(".tools output").inner_text()
                if page.locator("[data-quest-list]").count():
                    page.locator("[data-quest]").first.check()
                    assert "this visit" in page.locator("[data-quest-status]").first.inner_text()
                    assert page.locator("[data-quest-list] output").first.inner_text() == "1/4 complete"
                if page.locator(".calc").count():
                    page.locator(".calc input").first.fill("100")
                    assert "this visit" in page.locator("[data-calc-status]").inner_text()
                    assert page.locator(".calc output").inner_text().endswith(": 100")
            print(
                path.name,
                "passed • desktop, touch, keyboard, file offline, print, persistence, clipboard and storage fallback",
            )
        browser.close()


if __name__ == "__main__":
    main()
