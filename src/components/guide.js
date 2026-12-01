(() => {
  "use strict";
  document.documentElement.classList.add("enhanced");
  let active = null,
    pinned = false,
    closing = false,
    timer;
  function position() {
    if (!active) return;
    const anchor = active.querySelector("summary").getBoundingClientRect();
    const panel = active.querySelector(".bubble");
    const margin = 6, gap = 8;
    const width = panel.offsetWidth, height = panel.offsetHeight;
    const clamp = (n, lo, hi) => Math.max(lo, Math.min(n, Math.max(lo, hi)));
    let left, top, placement;
    // Prefer lateral placement to preserve access to the rows directly below.
    if (anchor.right + gap + width <= innerWidth - margin) {
      left = anchor.right + gap;
      top = anchor.top;
      placement = "right";
    } else if (anchor.left - gap - width >= margin) {
      left = anchor.left - gap - width;
      top = anchor.top;
      placement = "left";
    } else {
      // Narrow viewports: use the larger vertical space, without intercepting
      // other links during a transient hover. Clicking/tapping pins the panel.
      left = anchor.left;
      const below = innerHeight - margin - anchor.bottom;
      const above = anchor.top - margin;
      placement = below >= height + gap || below >= above ? "below" : "above";
      top = placement === "below" ? anchor.bottom + gap : anchor.top - height - gap;
    }
    panel.dataset.placement = placement;
    panel.style.left = clamp(left, margin, innerWidth - width - margin) + "px";
    panel.style.top = clamp(top, margin, innerHeight - height - margin) + "px";
  }
  function dismiss(restore = false) {
    clearTimeout(timer);
    if (!active) return;
    const summary = active.querySelector("summary");
    active.open = false;
    delete active.dataset.pinned;
    summary.setAttribute("aria-expanded", "false");
    active = null;
    pinned = false;
    if (restore) {
      closing = true;
      summary.focus({ preventScroll: true });
      closing = false;
    }
  }
  function show(details, pin) {
    clearTimeout(timer);
    if (closing || (pinned && !pin && active !== details)) return;
    if (active !== details) dismiss();
    active = details;
    pinned ||= pin;
    details.dataset.pinned = pinned ? "true" : "false";
    details.open = true;
    details.querySelector("summary").setAttribute("aria-expanded", "true");
    position();
  }
  function leave(details) {
    if (active !== details) return;
    clearTimeout(timer);
    timer = setTimeout(() => {
      if (
        active === details &&
        !pinned &&
        !details.matches(":hover") &&
        !details.contains(document.activeElement)
      )
        dismiss();
    }, 250);
  }
  function focusPreview(details) {
    if (closing) return;
    if (active && active !== details) dismiss();
    show(details, false);
  }
  // Only physical pointer movement opens a hover preview. A scroll, focus-induced
  // layout shift or floating panel appearing beneath a stationary pointer must
  // not steal the keyboard-selected preview.
  let pointerX = null, pointerY = null;
  document.addEventListener("pointermove", (e) => {
    if (e.pointerType === "touch") return;
    if (e.clientX === pointerX && e.clientY === pointerY) return;
    pointerX = e.clientX;
    pointerY = e.clientY;
    let details = e.target.closest(".preview");
    if (!details) {
      const next = e.target.closest("a")?.nextElementSibling;
      if (next?.matches(".preview.info")) details = next;
    }
    if (details) show(details, false);
    else if (active) leave(active);
  }, {passive: true});
  document.querySelectorAll(".preview").forEach((details) => {
    const summary = details.querySelector("summary");
    summary.setAttribute("aria-expanded", "false");
    const link = details.previousElementSibling;
    if (details.classList.contains("info") && link?.tagName === "A") {
      link.addEventListener("pointerleave", () => leave(details));
      link.addEventListener("focus", () => focusPreview(details));
      link.addEventListener("blur", () => leave(details));
    }
    details.addEventListener("pointerleave", () => leave(details));
    summary.addEventListener("focus", () => focusPreview(details));
    details.addEventListener("focusout", () => leave(details));
    summary.addEventListener("click", (e) => {
      e.preventDefault();
      if (pinned && active === details) dismiss();
      else show(details, true);
    });
    details
      .querySelector(".close")
      ?.addEventListener("click", () => dismiss(true));
  });
  document.addEventListener("pointerdown", (e) => {
    if (active && !active.contains(e.target)) dismiss();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && active) {
      e.preventDefault();
      dismiss(active.contains(document.activeElement));
    }
  });
  window.addEventListener("scroll", position, true);
  window.addEventListener("resize", position);
  let printOpen = [];
  window.addEventListener("beforeprint", () => {
    dismiss();
    printOpen = [...document.querySelectorAll(".coin,.note")];
    printOpen.forEach((d) => (d.open = true));
  });
  window.addEventListener("afterprint", () =>
    printOpen.forEach((d) => (d.open = false)),
  );

  document.querySelectorAll(".tools").forEach((tools) => {
    const section = tools.closest("section");
    const boxes = [...section.querySelectorAll("[data-key]")];
    const key = ["suma", "v1", document.body.dataset.guide, section.id].join(
      "/",
    );
    const status = tools.querySelector("output");
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      if (Array.isArray(saved))
        boxes.forEach((b) => (b.checked = saved.includes(b.dataset.key)));
    } catch {
      /* Browser may deny file storage; controls still work in memory. */
    }
    function save() {
      tools.querySelector("textarea")?.remove();
      try {
        localStorage.setItem(
          key,
          JSON.stringify(
            boxes.filter((b) => b.checked).map((b) => b.dataset.key),
          ),
        );
      } catch {
        status.textContent = "Progress applies to this visit.";
      }
    }
    boxes.forEach((b) => b.addEventListener("change", save));
    tools
      .querySelector('[data-action="reset"]')
      .addEventListener("click", () => {
        if (
          !boxes.some((b) => b.checked) ||
          !confirm("Clear the checks in this list?")
        )
          return;
        boxes.forEach((b) => (b.checked = false));
        status.textContent = "Checklist cleared.";
        save();
      });
    tools
      .querySelector('[data-action="copy"]')
      .addEventListener("click", async () => {
        tools.querySelector("textarea")?.remove();
        const remaining = boxes
          .filter((b) => !b.checked)
          .map((b) => b.dataset.copy)
          .join("\n");
        if (!remaining) {
          status.textContent = "Everything is checked.";
          return;
        }
        try {
          await navigator.clipboard.writeText(remaining);
          status.textContent = "Remaining supplies copied.";
        } catch {
          const field = document.createElement("textarea");
          field.value = remaining;
          field.readOnly = true;
          field.setAttribute("aria-label", "Remaining supplies to copy");
          tools.append(field);
          field.select();
          status.textContent = "Copy the selected list.";
        }
      });
  });
  document.querySelectorAll(".calc").forEach((calc) => {
    const fields = [...calc.querySelectorAll("input")];
    function update() {
      calc.querySelector("output").textContent = fields.every((f) =>
        f.checkValidity(),
      )
        ? calc.dataset.result +
          ": " +
          fields.reduce((n, f) => n + f.valueAsNumber, 0)
        : "Enter a whole number within each field’s range.";
    }
    calc.addEventListener("input", update);
    update();
  });
})();

document.querySelectorAll("[data-quest]").forEach(box => {
  const key = ["suma", "quest", document.body.dataset.guide, box.dataset.quest].join("/");
  try { box.checked = localStorage.getItem(key) === "1"; } catch {}
  box.addEventListener("change", () => {
    try { localStorage.setItem(key, box.checked ? "1" : "0"); } catch {}
  });
});
