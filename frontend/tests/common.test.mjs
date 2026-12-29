import assert from "node:assert/strict";
import { test } from "node:test";
import { apiFetch, ApiError } from "../src/lib/api.ts";
import { formatPrice } from "../src/lib/price.ts";

test("prices use integer bani, two decimals and the RON code in both languages", () => {
  assert.match(formatPrice(4990, "ro"), /^49,90\sRON$/);
  assert.match(formatPrice(4990, "en"), /^RON\s49\.90$/);
  assert.match(formatPrice(0, "ro"), /^0,00\sRON$/);
  assert.throws(() => formatPrice(49.9, "en"), TypeError);
});

test("requests stay under /api and include same-origin cookies", async (t) => {
  t.mock.method(globalThis, "fetch", async (url, init) => {
    assert.equal(url, "/api/health");
    assert.equal(init.credentials, "same-origin");
    assert.equal(init.cache, "no-store");
    return Response.json({ status: "ok" });
  });
  assert.deepEqual(await apiFetch("/health"), { status: "ok" });
});

test("domain errors keep the HTTP status and code", async (t) => {
  t.mock.method(globalThis, "fetch", async () =>
    Response.json({ code: "SERVICE_UNAVAILABLE" }, { status: 503 })
  );
  await assert.rejects(apiFetch("/health"), (error) =>
    error instanceof ApiError && error.status === 503 && error.code === "SERVICE_UNAVAILABLE"
  );
});

test("a 204 response has no JSON body", async (t) => {
  t.mock.method(globalThis, "fetch", async () => new Response(null, { status: 204 }));
  assert.equal(await apiFetch("/probe", { method: "DELETE" }), undefined);
});
