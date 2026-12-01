
// Loaded after the shared checklist restores saved checks.
document.querySelectorAll(".check-progress").forEach(panel => {
  const section = panel.closest("section");
  const boxes = [...section.querySelectorAll("input[data-value]")];
  const scopes = {required:boxes.filter(box => box.dataset.required === "1"),optional:boxes.filter(box => box.dataset.required === "0"),all:boxes};

  function currency(element, value) {
    const units = [[Math.floor(value / 10000), "gold", "g"], [Math.floor(value / 100) % 100, "silver", "s"], [value % 100, "copper", "c"]];
    const nonzero = units.filter(([n]) => n);
    const parts = nonzero.length ? nonzero : [[0, "copper", "c"]];
    element.replaceChildren();
    parts.forEach(([amount, name, suffix], index) => {
      if (index) element.append(" ");
      const span = document.createElement("span");
      span.className = "currency-" + name;
      span.textContent = amount + suffix;
      element.append(span);
    });
  }

  function refresh() {
    panel.querySelectorAll("tbody tr").forEach(row => {
      const items = scopes[row.dataset.budgetScope];
      const checked = items.filter(item => item.checked);
      const sum = list => list.reduce((n, box) => n + Number(box.dataset.value), 0);
      row.querySelector("[data-count]").textContent = checked.length + "/" + items.length;
      currency(row.querySelector("[data-checked]"), sum(checked));
      currency(row.querySelector("[data-remaining]"), sum(items) - sum(checked));
    });
  }
  section.addEventListener("change", refresh);
  section.querySelector('[data-action="reset"]').addEventListener("click", refresh);
  refresh();
  panel.hidden = false;
});
