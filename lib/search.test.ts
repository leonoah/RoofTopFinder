import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { partiesOn, isDate, addDays } from "./search.ts";
import { findImage } from "./cover.ts";
import { CITIES, findCity } from "./cities.ts";
import type { Party } from "./types.ts";
const all: Party[] = JSON.parse(readFileSync(new URL("../data/parties.json", import.meta.url), "utf8"));
const ids = (c: string, d: string) => partiesOn(all, c, d).onDate.map((p) => p.id);

test("city names resolve in Hebrew, English and aliases", () => {
  for (const [q, id] of [["ת״א", "tel-aviv"], ["Tel-Aviv", "tel-aviv"], ["  NYC ", "new-york"], ["פריס", "paris"], ["לוס אנג'לס", "los-angeles"]]) assert.equal(findCity(q)?.id, id);
  assert.equal(findCity("Reykjavik"), undefined);
});
test("weekly lines follow the weekday", () => {
  assert.ok(ids("singapore", "2026-12-26").includes("sin-elevate")); // Saturday
  assert.ok(!ids("singapore", "2026-12-27").includes("sin-elevate"));
});
test("seasons and end dates are respected", () => {
  assert.ok(!ids("new-york", "2026-12-27").includes("nyc-azure"));
  assert.ok(ids("new-york", "2027-06-06").includes("nyc-azure"));
  assert.ok(ids("miami", "2026-12-30").includes("mia-ladies"));
  assert.ok(!ids("miami", "2027-01-06").includes("mia-ladies"));
});
test("a dated event replaces the regular night at the same venue", () => {
  const r = partiesOn(all, "bangkok", "2026-12-31");
  assert.ok(r.onDate.some((p) => p.id === "bkk-tichuca-nye"));
  assert.ok(![...r.onDate, ...r.venues].some((p) => p.id === "bkk-tichuca" || p.id === "bkk-pastel"));
});
test("the preview picture is read from page metadata", () => {
  const u = "https://a.example/x/y";
  assert.equal(findImage('<meta content="/p.jpg?a=1&amp;b=2" property="og:image">', u), "https://a.example/p.jpg?a=1&b=2");
  assert.equal(findImage("<meta name='twitter:image' content='http://b.example/q.png'>", u), "https://b.example/q.png");
  assert.equal(findImage('<meta property="og:image" content="javascript:alert(1)">', u), null);
  assert.equal(findImage("<p>none</p>", u), null);
});
test("dates are validated", () => {
  assert.ok(isDate("2028-02-29")); assert.ok(!isDate("2027-02-29")); assert.ok(!isDate("x"));
  assert.equal(addDays("2026-12-31", 1), "2027-01-01");
});
test("catalogue rows are complete", () => {
  for (const p of all) {
    assert.ok(CITIES.some((c) => c.id === p.city), p.id);
    assert.ok(Number.isFinite(p.lat) && Number.isFinite(p.lon), p.id);
    assert.match(p.url, /^https:\/\//); assert.match(p.source, /^https:\/\//);
    assert.ok(readFileSync(new URL(`../public/art/${p.id}.webp`, import.meta.url)).length > 1000);
  }
});
