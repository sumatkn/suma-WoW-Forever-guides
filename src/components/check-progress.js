
// Loaded after the shared checklist restores saved checks.
document.querySelectorAll(".check-progress").forEach(panel => {
  const section = panel.closest("section");
  const boxes = [...section.querySelectorAll("input[data-value]")];
  const scopes = [boxes.filter(box => box.dataset.required === "1"), boxes];

  function currency(value) {
    const units = [[Math.floor(value / 10000), "g"], [Math.floor(value / 100) % 100, "s"], [value % 100, "c"]];
    return units.filter(([n]) => n).map(([n, unit]) => n + unit).join(" ") || "0c";
  }

  function refresh() {
    panel.querySelectorAll("tbody tr").forEach((row, index) => {
      const items = scopes[index];
      const checked = items.filter(item => item.checked);
      const sum = list => list.reduce((n, box) => n + Number(box.dataset.value), 0);
      row.querySelector("[data-count]").textContent = checked.length + "/" + items.length;
      row.querySelector("[data-checked]").textContent = currency(sum(checked));
      row.querySelector("[data-remaining]").textContent = currency(sum(items) - sum(checked));
    });
  }
  section.addEventListener("change", refresh);
  section.querySelector('[data-action="reset"]').addEventListener("click", refresh);
  refresh();
  panel.hidden = false;
});
