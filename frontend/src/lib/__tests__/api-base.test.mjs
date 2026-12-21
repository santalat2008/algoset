import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

test("api client falls back to the local backend URL", () => {
  const src = readFileSync(new URL("../api.js", import.meta.url), "utf8");
  assert.match(src, /NEXT_PUBLIC_API_URL \|\| "http:\/\/localhost:8000\/api"/);
});
