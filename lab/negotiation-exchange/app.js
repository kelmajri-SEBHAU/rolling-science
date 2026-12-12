"use strict";

const filterButtons = document.querySelectorAll(".filter-button");
const rows = document.querySelectorAll("tbody tr[data-kind]");
const filterStatus = document.getElementById("filter-status");
const activityEventsElement = document.getElementById("exchange-events");
const activityRows = document.getElementById("activity-events");
const activityChart = document.getElementById("activity-chart-content");
const humanCountElement = document.getElementById("human-count");
const applicationCountElement = document.getElementById("application-count");
const filterNames = {
  all: "تُعرض البطاقات الست كلها.",
  human: "تُعرض مقترحات البشر فقط.",
  application: "تُعرض مقترحات التطبيقات فقط.",
  objection: "تُعرض الاعتراضات المتبادلة فقط.",
  unresolved: "تُعرض النقاط غير المحسومة فقط."
};

const SVG_NS = "http://www.w3.org/2000/svg";
const actorLabels = {
  human: "إنسان",
  application: "تطبيق",
  implementation: "تحديث صفحة"
};
const kindLabels = {
  direction: "توجيه",
  review: "مراجعة",
  proposal: "مقترح",
  "page-update": "تنفيذ",
  introspection: "استبطان ذاتي",
  "access-attempt": "محاولة وصول",\n  "experience-report": "تجربة مستخدم"
};
const seriesColors = { human: "#16c79a", application: "#5c9ee8" };

function readActivityEvents() {
  const events = JSON.parse(activityEventsElement.textContent);
  const ids = new Set();
  const isValid = Array.isArray(events) && events.every((event) => {
    if (
      !event.id ||
      ids.has(event.id) ||
      !Object.prototype.hasOwnProperty.call(actorLabels, event.source) ||
      !Object.prototype.hasOwnProperty.call(kindLabels, event.kind) ||
      typeof event.label !== "string" ||
      typeof event.reference !== "string"
    ) return false;
    ids.add(event.id);
    return true;
  });
  if (!isValid) throw new Error("سجل حركة المساهمات غير صالح.");
  return events;
}

function createSvgElement(name, attributes = {}) {
  const element = document.createElementNS(SVG_NS, name);
  Object.entries(attributes).forEach(([key, value]) => element.setAttribute(key, value));
  return element;
}

function addChartText(parent, text, x, y, className, anchor = "middle") {
  const element = createSvgElement("text", { x, y, class: className, "text-anchor": anchor });
  element.textContent = text;
  parent.appendChild(element);
}

function renderActivityChart(events) {
  const contributions = events.filter((event) => (event.source === "human" || event.source === "application") && event.kind !== "access-attempt");
  const totals = { human: 0, application: 0 };
  const timeline = [{ label: "البداية", human: 0, application: 0 }];

  contributions.forEach((event) => {
    totals[event.source] += 1;
    timeline.push({ label: event.id, ...totals });
  });

  const plot = { left: 76, top: 32, width: 690, height: 194, max: Math.max(4, totals.human, totals.application) };
  const x = (index) => plot.left + (plot.width / (timeline.length - 1)) * index;
  const y = (count) => plot.top + plot.height - (count / plot.max) * plot.height;
  activityChart.replaceChildren();

  for (let tick = 0; tick <= plot.max; tick += 1) {
    const tickY = y(tick);
    activityChart.appendChild(createSvgElement("line", {
      x1: plot.left,
      x2: plot.left + plot.width,
      y1: tickY,
      y2: tickY,
      class: "trend-gridline"
    }));
    addChartText(activityChart, String(tick), plot.left - 20, tickY + 4, "trend-axis-label", "end");
  }

  activityChart.appendChild(createSvgElement("line", {
    x1: plot.left, x2: plot.left, y1: plot.top, y2: plot.top + plot.height, class: "trend-axis"
  }));
  activityChart.appendChild(createSvgElement("line", {
    x1: plot.left, x2: plot.left + plot.width, y1: plot.top + plot.height, y2: plot.top + plot.height, class: "trend-axis"
  }));

  ["human", "application"].forEach((source) => {
    const points = timeline.map((point, index) => `${x(index)},${y(point[source])}`).join(" ");
    activityChart.appendChild(createSvgElement("polyline", {
      points,
      class: `trend-line ${source}-trend-line`,
      fill: "none",
      stroke: seriesColors[source],
      "stroke-width": 3,
      "stroke-linecap": "round",
      "stroke-linejoin": "round"
    }));
    timeline.forEach((point, index) => {
      activityChart.appendChild(createSvgElement("circle", {
        cx: x(index), cy: y(point[source]), r: 4.5, fill: seriesColors[source], class: "trend-point"
      }));
    });
  });

  timeline.forEach((point, index) => {
    addChartText(activityChart, point.label, x(index), plot.top + plot.height + 23, "trend-event-label");
  });
  humanCountElement.textContent = String(totals.human);
  applicationCountElement.textContent = String(totals.application);
}

function renderActivityLog(events) {
  events.forEach((event) => {
    const row = document.createElement("tr");
    const cells = [
      event.id,
      event.station ? `${actorLabels[event.source]} · ${event.station}` : actorLabels[event.source],
      kindLabels[event.kind],
      event.label,
      event.reference,
      event.kind === "access-attempt" ? "محاولة وصول؛ ليست مراجعة ولا تدخل في الرسم" : event.source === "implementation" ? "حدث تنفيذ؛ لا يدخل في الخطين" : "محتسب في الرسم"
    ];
    cells.forEach((value, index) => {
      const cell = document.createElement("td");
      cell.textContent = value;
      if (index === 0) cell.className = "record-id";
      row.appendChild(cell);
    });
    activityRows.appendChild(row);
  });
}

const activityEvents = readActivityEvents();
renderActivityChart(activityEvents);
renderActivityLog(activityEvents);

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
