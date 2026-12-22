/**
 * Adaptación sin red de la matriz local de búsqueda de candidaturas.
 * Funciones de fechas y concurrencia conservadas del proyecto local.
 */
import { pathToFileURL } from "node:url";

function madridDate(date = new Date()) {
  const parts = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Madrid", year: "numeric", month: "2-digit", day: "2-digit" }).formatToParts(date);
  const get = type => parts.find(part => part.type === type)?.value;
  return `${get("year")}-${get("month")}-${get("day")}`;
}

function shiftDate(iso, days) {
  const date = new Date(`${iso}T12:00:00Z`);
  date.setUTCDate(date.getUTCDate() + days);
  return date.toISOString().slice(0, 10);
}

async function mapLimit(values, limit, fn) {
  const results = new Array(values.length);
  let next = 0;
  const workers = Array.from({ length: Math.min(limit, values.length) }, async () => {
    while (true) {
      const index = next++;
      if (index >= values.length) return;
      results[index] = await fn(values[index], index);
    }
  });
  await Promise.all(workers);
  return results;
}

function isInWindow(date, start, end) { return typeof date === "string" && date >= start && date <= end; }


export { madridDate, shiftDate, mapLimit, isInWindow };

function validDate(value) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const parsed = new Date(value + "T12:00:00Z");
  return Number.isFinite(parsed.valueOf()) && parsed.toISOString().slice(0, 10) === value;
}

function normalizeUrl(value) {
  try {
    const url = new URL(value);
    if (!["http:", "https:"].includes(url.protocol) || url.username || url.password) return null;
    url.hash = "";
    return url.href.replace(/\/+$/, "");
  } catch {
    return null;
  }
}

export async function runMatrix({ terms, scopes, start, end, searchPage,
  limit = 50, concurrency = 4, maxPages = 20 }) {
  if (!Array.isArray(terms) || !terms.length || terms.some(x => typeof x !== "string" || !x.trim()) ||
      !Array.isArray(scopes) || !scopes.length || scopes.some(x => typeof x !== "string" || !x.trim()) ||
      typeof searchPage !== "function" || !validDate(start) || !validDate(end) || start > end ||
      !Number.isInteger(limit) || limit < 1 || limit > 100 ||
      !Number.isInteger(concurrency) || concurrency < 1 || concurrency > 8 ||
      !Number.isInteger(maxPages) || maxPages < 1 || maxPages > 500) {
    throw new Error("Configuración de matriz inválida");
  }
  const tasks = scopes.flatMap(scope => terms.map(term => ({ scope, term })));
  const reports = await mapLimit(tasks, concurrency, async task => {
    const pages = [], hits = [];
    let error = null, capped = false, invalidRows = 0, received = 0, reportedTotal = null;
    for (let page = 1; page <= maxPages; page++) {
      try {
        const response = await searchPage({ ...task, page, limit });
        if (!response || !Array.isArray(response.results)) throw new Error("Respuesta inválida");
        const rows = response.results;
        if (rows.length > limit) throw new Error("La página supera el límite solicitado");
        if (response.total != null) {
          if (!Number.isInteger(response.total) || response.total < 0) throw new Error("Total inválido");
          if (reportedTotal !== null && reportedTotal !== response.total) throw new Error("El total cambió durante la búsqueda");
          reportedTotal = response.total;
        }
        pages.push({ page, count: rows.length });
        received += rows.length;
        for (const row of rows) {
          if (!row || typeof row.url !== "string") { invalidRows++; continue; }
          const url = normalizeUrl(row.url);
          if (!url) { invalidRows++; continue; }
          const date = validDate(row.date) ? row.date : null;
          if (date && !isInWindow(date, start, end)) continue;
          hits.push({ url, date, occurrence: { ...task, page } });
        }
        if (reportedTotal !== null && received > reportedTotal) throw new Error("Se recibieron más filas que el total comunicado");
        if (reportedTotal !== null && received === reportedTotal) break;
        if (rows.length < limit) {
          if (reportedTotal !== null && received < reportedTotal) throw new Error("Página incompleta respecto al total comunicado");
          break;
        }
        if (page === maxPages) capped = true;
      } catch (failure) {
        error = { page, message: String(failure?.message || failure) };
        break;
      }
    }
    return { ...task, pages, hits, error, capped, invalidRows };
  });
  const byUrl = new Map();
  for (const report of reports) {
    for (const hit of report.hits) {
      const current = byUrl.get(hit.url);
      if (current) {
        current.occurrences.push(hit.occurrence);
        if (!current.date && hit.date) current.date = hit.date;
      } else {
        byUrl.set(hit.url, { url: hit.url, date: hit.date, occurrences: [hit.occurrence] });
      }
    }
  }
  const queries = reports.map(({ hits, ...report }) => report);
  const listings = [...byUrl.values()];
  return { complete: queries.every(q => !q.error && !q.capped && q.invalidRows === 0),
    interval: { start, end }, queries,
    verified: listings.filter(x => x.date), unverified: listings.filter(x => !x.date) };
}

async function demo() {
  const fixtures = [
    { url: "https://ejemplo.test/oferta-a", date: "2026-12-20" },
    { url: "https://ejemplo.test/oferta-b", date: null },
    { url: "https://ejemplo.test/oferta-antigua", date: "2026-11-01" }
  ];
  return runMatrix({
    terms: ["analista SOC", "CTI"], scopes: ["España"],
    start: "2026-12-16", end: "2026-12-22", limit: 2,
    searchPage: async ({ page, limit }) => ({
      results: fixtures.slice((page - 1) * limit, page * limit), total: fixtures.length
    })
  });
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (!process.argv.includes("--demo")) {
    console.error("Uso: node matriz.mjs --demo");
    process.exitCode = 2;
  } else {
    demo().then(result => console.log(JSON.stringify(result, null, 2)))
      .catch(error => { console.error(error.message); process.exitCode = 1; });
  }
}

