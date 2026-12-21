import { test } from "node:test";
import assert from "node:assert/strict";
import {
  difficultyLabel,
  formatDuration,
  formatTashkent,
  isFinalStatus,
  lessonStateMeta,
  nextLesson,
  pollSubmission,
  statusLabel,
  statusTone,
  timeUntil,
  trackProgress,
} from "../learn.mjs";

test("statuses: final detection, labels and tones", () => {
  assert.equal(isFinalStatus("Accepted"), true);
  assert.equal(isFinalStatus("Pending"), false);
  assert.equal(isFinalStatus("Running"), false);
  assert.equal(statusLabel("Wrong Answer"), "Noto'g'ri javob");
  assert.equal(statusLabel("Something"), "Something");
  assert.equal(statusTone("Accepted"), "success");
  assert.equal(statusTone("Running"), "pending");
  assert.equal(statusTone("Time Limit Exceeded"), "error");
});

test("pollSubmission waits until the verdict is final", async () => {
  const states = ["Pending", "Running", "Running", "Accepted"];
  let calls = 0;
  const seen = [];
  const sleeps = [];
  const result = await pollSubmission(
    async (id) => ({ id, status: states[Math.min(calls++, states.length - 1)], is_final: calls >= states.length }),
    7,
    { interval: 100, onUpdate: (s) => seen.push(s.status), sleep: async (ms) => sleeps.push(ms) },
  );
  assert.equal(result.status, "Accepted");
  assert.deepEqual(seen, states);
  assert.deepEqual(sleeps, [100, 150, 225]);
});

test("pollSubmission gives up after the timeout", async () => {
  const result = await pollSubmission(async () => ({ status: "Pending", is_final: false }), 1, {
    interval: 1000, timeoutMs: 2500, sleep: async () => {},
  });
  assert.equal(result.status, "Pending");
});

test("track progress and next lesson", () => {
  const track = {
    modules: [
      { lessons: [{ slug: "a", state: "completed" }, { slug: "b", state: "unlocked" }] },
      { lessons: [{ slug: "c", state: "locked" }] },
    ],
  };
  assert.deepEqual(trackProgress(track), { done: 1, total: 3, percent: 33 });
  assert.equal(nextLesson(track).slug, "b");
  assert.equal(nextLesson({ modules: [] }), null);
  assert.equal(lessonStateMeta("weird").label, "Yopiq");
  assert.equal(difficultyLabel("Hard"), "Qiyin");
});

test("time formatting is in Tashkent time", () => {
  assert.equal(formatTashkent("2026-01-01T14:35:00Z"), "01.01.2026, 19:35");
  assert.equal(formatDuration(7200), "2 soat");
  assert.equal(formatDuration(8100), "2 soat 15 daqiqa");
  assert.equal(formatDuration(1800), "30 daqiqa");
  const now = Date.parse("2026-01-01T00:00:00Z");
  assert.equal(timeUntil("2026-01-01T00:45:00Z", now), "45 daqiqa");
  assert.equal(timeUntil("2026-01-02T03:00:00Z", now), "1 kun 3 soat");
  assert.equal(timeUntil("2025-12-31T00:00:00Z", now), "boshlandi");
});
