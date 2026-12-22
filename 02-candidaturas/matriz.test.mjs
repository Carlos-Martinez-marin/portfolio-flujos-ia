import test from "node:test";
import assert from "node:assert/strict";
import { madridDate, shiftDate, mapLimit, runMatrix } from "./matriz.mjs";

const options = {
  terms: ["SOC", "CTI"], scopes: ["España"], start: "2026-12-16",
  end: "2026-12-22", limit: 2, concurrency: 2
};

test("fecha de Madrid y desplazamiento de calendario", () => {
  assert.equal(madridDate(new Date("2026-12-21T23:30:00Z")), "2026-12-22");
  assert.equal(shiftDate("2026-03-01", -1), "2026-02-28");
});

test("concurrencia acotada y orden estable", async () => {
  let active = 0, peak = 0;
  const result = await mapLimit([3, 2, 1, 0], 2, async value => {
    active++; peak = Math.max(peak, active);
    await Promise.resolve();
    active--;
    return value * 2;
  });
  assert.equal(peak, 2);
  assert.deepEqual(result, [6, 4, 2, 0]);
});

test("paginación, fechas, duplicados y apariciones", async () => {
  const rows = [
    { url: "https://ejemplo.test/a/", date: "2026-12-20" },
    { url: "https://ejemplo.test/b", date: null },
    { url: "https://ejemplo.test/antigua", date: "2026-01-01" }
  ];
  const result = await runMatrix({ ...options, searchPage: async ({ page, limit }) => ({
    results: rows.slice((page - 1) * limit, page * limit), total: rows.length
  }) });
  assert.equal(result.complete, true);
  assert.equal(result.queries[0].pages.length, 2);
  assert.equal(result.verified.length, 1);
  assert.equal(result.verified[0].occurrences.length, 2);
  assert.equal(result.unverified.length, 1);
});

test("un fallo no equivale a cero resultados", async () => {
  const result = await runMatrix({ ...options, searchPage: async ({ term }) => {
    if (term === "SOC") throw new Error("fuente no disponible");
    return { results: [], total: 0 };
  } });
  assert.equal(result.complete, false);
  assert.equal(result.queries[0].error.page, 1);
  assert.equal(result.queries[1].error, null);
});

test("el límite de páginas queda registrado", async () => {
  const result = await runMatrix({ ...options, maxPages: 1,
    searchPage: async () => ({ results: [{ url: "https://ejemplo.test/a" }, { url: "https://ejemplo.test/b" }] })
  });
  assert.equal(result.complete, false);
  assert.equal(result.queries[0].capped, true);
});

test("rechaza configuraciones y fechas imposibles", async () => {
  await assert.rejects(runMatrix({ ...options, start: "2026-02-31", searchPage: async () => ({ results: [] }) }));
  await assert.rejects(runMatrix({ ...options, concurrency: 0, searchPage: async () => ({ results: [] }) }));
});

test("una URL inválida impide declarar completa la búsqueda", async () => {
  const result = await runMatrix({ ...options, terms: ["SOC"],
    searchPage: async () => ({ results: [
      { url: "https://ejemplo.test/a", date: "2026-12-20" },
      { url: "sin-url", date: "2026-12-20" }
    ], total: 2 })
  });
  assert.equal(result.complete, false);
  assert.equal(result.queries[0].invalidRows, 1);
  assert.equal(result.verified.length, 1);
});

test("una página corta con filas pendientes registra el error", async () => {
  const result = await runMatrix({ ...options, terms: ["SOC"],
    searchPage: async () => ({ results: [{ url: "https://ejemplo.test/a" }], total: 3 })
  });
  assert.equal(result.complete, false);
  assert.match(result.queries[0].error.message, /Página incompleta/);
});

test("un total cambiante impide declarar completa la búsqueda", async () => {
  const result = await runMatrix({ ...options, terms: ["SOC"],
    searchPage: async ({ page }) => page === 1
      ? { results: [{ url: "https://ejemplo.test/a" }, { url: "https://ejemplo.test/b" }], total: 3 }
      : { results: [{ url: "https://ejemplo.test/c" }], total: 4 }
  });
  assert.equal(result.complete, false);
  assert.equal(result.queries[0].error.page, 2);
});

test("también registra excepciones sin objeto Error", async () => {
  const result = await runMatrix({ ...options, terms: ["SOC"], searchPage: async () => { throw null; } });
  assert.equal(result.complete, false);
  assert.equal(result.queries[0].error.message, "null");
});

