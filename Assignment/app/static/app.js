function $(sel) { return document.querySelector(sel); }

function tableFrom(payload) {
  if (!payload.rows || !payload.rows.length) {
    return '<p class="empty">No matches.</p>';
  }
  const vars = payload.vars;
  const head = vars.map((v) => `<th>${v}</th>`).join("");
  const body = payload.rows
    .map((row) => `<tr>${vars.map((v) => `<td>${pretty(row[v])}</td>`).join("")}</tr>`)
    .join("");
  return `<table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table>`;
}

function pretty(value) {
  if (!value) return "";
  const hash = value.lastIndexOf("#");
  return hash >= 0 ? value.slice(hash + 1) : value.replace(/^"|"@en$/g, "").replace(/"\^\^.+$/, "");
}

async function json(url, opts) {
  const res = await fetch(url, opts);
  return res.json();
}

document.querySelectorAll(".tab").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab").forEach((b) => b.classList.remove("on"));
    document.querySelectorAll(".panel").forEach((p) => p.classList.remove("on"));
    btn.classList.add("on");
    document.getElementById(btn.dataset.tab).classList.add("on");
  });
});

document.querySelectorAll(".cq").forEach((btn) => {
  btn.addEventListener("click", async () => {
    document.querySelectorAll(".cq").forEach((b) => b.classList.remove("on"));
    btn.classList.add("on");
    const data = await json(`/api/query/${btn.dataset.cq}`);
    const box = $("#sparql");
    box.textContent = data.sparql;
    box.classList.remove("hidden");
    $("#cq-table").innerHTML = tableFrom(data);
  });
});

async function boot() {
  const stats = await json("/api/stats");
  $("#stats").innerHTML = Object.entries(stats)
    .map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`)
    .join("");

  const symptoms = await json("/api/symptoms");
  $("#diag-form").innerHTML = symptoms.rows
    .map((r) => {
      const id = pretty(r.s);
      return `<label><input type="checkbox" name="sym" value="${id}"> ${pretty(r.label)}</label>`;
    })
    .join("");
}

$("#diag-run").addEventListener("click", async () => {
  const symptoms = [...document.querySelectorAll("#diag-form input:checked")].map((i) => i.value);
  const data = await json("/api/diagnose", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ symptoms }),
  });
  $("#diag-table").innerHTML = tableFrom(data);
});

$("#rec-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(e.target);
  const qs = new URLSearchParams(fd);
  const data = await json(`/api/recommend?${qs}`);
  $("#rec-table").innerHTML = tableFrom(data);
});

boot();
