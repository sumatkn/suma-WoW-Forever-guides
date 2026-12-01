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
  // Native anchors remain usable without JavaScript; JS only enhances the
  // compact sticky navigation and highlights the current chapter.
  const navigation = document.querySelector(".guide-navigation");
  if (navigation) {
    const nav = navigation.querySelector("nav");
    const links = [...nav.querySelectorAll("a[href^='#']")];
    const targets = links.map(link => document.getElementById(link.hash.slice(1)));
    let selected = -1, scheduled = false;
    function refreshNavigation() {
      scheduled = false;
      document.documentElement.style.setProperty("--guide-nav-offset", (navigation.offsetHeight + 12) + "px");
      const edge = Math.max(0, navigation.getBoundingClientRect().bottom) + 16;
      let index = -1;
      if (navigation.getBoundingClientRect().top <= 1) {
        targets.forEach((target, i) => {
          if (target && target.getBoundingClientRect().top <= edge) index = i;
        });
      }
      if (index === selected) return;
      selected = index;
      links.forEach((link, i) => {
        if (i === index) link.setAttribute("aria-current", "location");
        else link.removeAttribute("aria-current");
      });
      if (index >= 0) {
        const rect = links[index].getBoundingClientRect();
        const area = nav.getBoundingClientRect();
        if (rect.left < area.left) nav.scrollLeft -= area.left - rect.left + 4;
        else if (rect.right > area.right) nav.scrollLeft += rect.right - area.right + 4;
      }
    }
    function scheduleNavigation() {
      if (scheduled) return;
      scheduled = true;
      requestAnimationFrame(refreshNavigation);
    }
    navigation.addEventListener("click", (event) => {
      if (event.target.closest("a")) dismiss();
    });
    window.addEventListener("scroll", scheduleNavigation, {passive: true});
    window.addEventListener("resize", scheduleNavigation);
    if (typeof ResizeObserver !== "undefined") new ResizeObserver(scheduleNavigation).observe(navigation);
    refreshNavigation();
  }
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
      if (Array.isArray(saved)) {
        // Legacy records contain no quantity; preserve existing matching keys.
        boxes.forEach((b) => (b.checked = saved.includes(b.dataset.key)));
      } else if (saved?.version === 2 && saved.items && typeof saved.items === "object") {
        boxes.forEach((b) => (b.checked = saved.items[b.dataset.key] === b.dataset.copy));
      }
    } catch {
      /* Browser may deny file storage; controls still work in memory. */
    }
    function save() {
      tools.querySelector("textarea")?.remove();
      try {
        localStorage.setItem(
          key,
          JSON.stringify(
            {version: 2, items: Object.fromEntries(boxes.filter((b) => b.checked)
              .map((b) => [b.dataset.key, b.dataset.copy]))},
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
    const key = ["suma", "calc", "v1", document.body.dataset.guide, calc.closest("section").id].join("/");
    const schema = JSON.stringify([calc.dataset.result, ...fields.map(f => [f.dataset.field, f.min, f.max, f.step, f.defaultValue])]);
    const status = calc.querySelector("[data-calc-status]");
    const result = calc.querySelector("output");
    const valid = () => fields.every(f => f.checkValidity() && Number.isSafeInteger(f.valueAsNumber));
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      if (saved?.schema === schema && Array.isArray(saved.values) && saved.values.length === fields.length
          && saved.values.every((v, i) => Number.isSafeInteger(v) && v >= Number(fields[i].min) && v <= Number(fields[i].max))) {
        fields.forEach((f, i) => f.value = saved.values[i]);
      }
    } catch {
      status.textContent = "Settings apply to this visit.";
    }
    function update(persist = false) {
      const ready = valid();
      result.textContent = ready ? calc.dataset.result + ": " + fields.reduce((n, f) => n + f.valueAsNumber, 0)
        : "Enter a whole number within each field’s range.";
      result.classList.toggle("invalid", !ready);
      if (persist && ready) {
        try {
          localStorage.setItem(key, JSON.stringify({schema, values: fields.map(f => f.valueAsNumber)}));
          status.textContent = "";
        } catch {
          status.textContent = "Settings apply to this visit.";
        }
      }
    }
    calc.addEventListener("input", () => update(true));
    calc.querySelector("[data-calc-reset]").addEventListener("click", () => {
      fields.forEach(f => f.value = f.defaultValue);
      update(true);
    });
    update();
  });

  document.querySelectorAll("section[data-component='quest-checklist']").forEach(section => {
    const boxes = [...section.querySelectorAll("[data-quest]")];
    const lists = [...section.querySelectorAll("[data-quest-list]")];
    const key = ["suma", "quest", "v2", document.body.dataset.guide, section.id].join("/");
    let storageDenied = false;
    try {
      const raw = localStorage.getItem(key);
      if (raw !== null) {
        const saved = JSON.parse(raw);
        if (saved && typeof saved === "object")
          boxes.forEach(b => b.checked = saved[b.dataset.quest] === b.dataset.task);
      } else {
        // Migrate legacy per-objective state once, retaining the current task text.
        boxes.forEach(b => b.checked = localStorage.getItem(
          ["suma", "quest", document.body.dataset.guide, b.dataset.quest].join("/")) === "1");
        localStorage.setItem(key, JSON.stringify(Object.fromEntries(boxes.filter(b => b.checked)
          .map(b => [b.dataset.quest, b.dataset.task]))));
      }
    } catch {
      storageDenied = true;
    }
    function refresh() {
      lists.forEach(list => {
        const tasks = [...list.querySelectorAll("[data-quest]")];
        const count = tasks.filter(b => b.checked).length;
        list.querySelector("output").textContent = count + "/" + tasks.length + " complete";
        list.querySelector("progress").value = count;
        list.querySelector("[data-quest-status]").textContent = storageDenied ? "Progress applies to this visit." : "";
      });
    }
    function save() {
      try {
        localStorage.setItem(key, JSON.stringify(Object.fromEntries(boxes.filter(b => b.checked)
          .map(b => [b.dataset.quest, b.dataset.task]))));
        storageDenied = false;
      } catch {
        storageDenied = true;
      }
      refresh();
    }
    boxes.forEach(b => b.addEventListener("change", save));
    lists.forEach(list => list.querySelector("[data-quest-reset]").addEventListener("click", () => {
      const tasks = [...list.querySelectorAll("[data-quest]")];
      if (tasks.some(b => b.checked) && !confirm("Clear this quest’s objectives?")) return;
      tasks.forEach(b => b.checked = false);
      save();
    }));
    refresh();
  });
})();
