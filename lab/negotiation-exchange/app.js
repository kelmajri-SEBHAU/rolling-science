"use strict";

const filterButtons = document.querySelectorAll(".filter-button");
const rows = document.querySelectorAll("tbody tr[data-kind]");
const filterStatus = document.getElementById("filter-status");
const filterNames = {
  all: "تُعرض البطاقات الست كلها.",
  human: "تُعرض مقترحات البشر فقط.",
  application: "تُعرض مقترحات التطبيقات فقط.",
  objection: "تُعرض الاعتراضات المتبادلة فقط.",
  unresolved: "تُعرض النقاط غير المحسومة فقط."
};

filterButtons.forEach((button) => {
  button.addEventListener("click", () => {
    const filter = button.dataset.filter;
    if (!Object.prototype.hasOwnProperty.call(filterNames, filter)) return;

    filterButtons.forEach((item) => {
      const active = item === button;
      item.classList.toggle("active", active);
      item.setAttribute("aria-pressed", String(active));
    });

    let visibleCount = 0;
    rows.forEach((row) => {
      const visible = filter === "all" || row.dataset.kind === filter;
      row.hidden = !visible;
      if (visible) visibleCount += 1;
    });

    if (filterStatus) {
      filterStatus.textContent = `${filterNames[filter]} عدد البطاقات الظاهرة: ${visibleCount}.`;
    }
  });
});
