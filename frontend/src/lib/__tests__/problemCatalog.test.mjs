import { test } from "node:test";
import assert from "node:assert/strict";
import {
  acceptanceLabel,
  difficultyKey,
  kindOf,
  matchesFilters,
  problemHref,
  sectionCounts,
  tagCounts,
} from "../problemCatalog.mjs";

const course = (over = {}) => ({
  track_slug: "python",
  track_title: "Python",
  module_title: "Sikllar",
  lesson_slug: "py-while",
  lesson_title: "while sikli",
  is_required: true,
  locked: false,
  ...over,
});

const problems = [
  { slug: "a", title_uz: "Raqamlar soni", difficulty: "Easy", tags: [], user_status: "solved", course: course(), submission_count: 4, acceptance_rate: 50 },
  { slug: "b", title_uz: "Teskari son", difficulty: "Medium", tags: ["Satrlar"], user_status: "unsolved", course: course({ is_required: false, locked: true }), submission_count: 0, acceptance_rate: 0 },
  { slug: "c", title_uz: "Ikki son", difficulty: "Hard", tags: ["Satrlar", "DP"], user_status: "attempted", course: null, submission_count: 1, acceptance_rate: 100 },
  { slug: "d", title_uz: "Graf", difficulty: "Hard", tags: [], user_status: "unsolved", course: course({ track_slug: "algorithms", track_title: "Algoritmlar" }), submission_count: 0, acceptance_rate: 0 },
];

const pick = (f) => problems.filter((p) => matchesFilters(p, f)).map((p) => p.slug);

test("difficulty keys accept English and Uzbek labels", () => {
  assert.equal(difficultyKey("Easy"), "easy");
  assert.equal(difficultyKey("O'rtacha"), "medium");
  assert.equal(difficultyKey("qiyin"), "hard");
  assert.equal(difficultyKey(""), "");
});

test("filters combine", () => {
  assert.deepEqual(pick({}), ["a", "b", "c", "d"]);
  assert.deepEqual(pick({ difficulty: "hard" }), ["c", "d"]);
  assert.deepEqual(pick({ section: "standalone" }), ["c"]);
  assert.deepEqual(pick({ section: "python", kind: "bonus" }), ["b"]);
  assert.deepEqual(pick({ kind: "required" }), ["a", "d"]);
  assert.deepEqual(pick({ status: "solved" }), ["a"]);
  assert.deepEqual(pick({ status: "unsolved" }), ["b", "c", "d"]);
  assert.deepEqual(pick({ tag: "satrlar" }), ["b", "c"]);
  assert.deepEqual(pick({ search: "while" }), ["a", "b", "d"]);
  assert.deepEqual(pick({ search: "  TESKARI " }), ["b"]);
});

test("kinds and links", () => {
  assert.equal(kindOf(problems[0]), "required");
  assert.equal(kindOf(problems[1]), "bonus");
  assert.equal(kindOf(problems[2]), "standalone");
  assert.equal(problemHref(problems[0]), "/problems/a");
  assert.equal(problemHref(problems[1]), "/learn/python/py-while");
  assert.equal(problemHref(problems[2]), "/problems/c");
});

test("section counts keep course order and put standalone last", () => {
  assert.deepEqual(
    sectionCounts(problems).map((s) => [s.key, s.title, s.count, s.solved]),
    [["python", "Python", 2, 1], ["algorithms", "Algoritmlar", 1, 0], ["standalone", "Mustaqil masalalar", 1, 0]],
  );
});

test("tag counts and acceptance labels are real numbers", () => {
  assert.deepEqual(tagCounts(problems), [{ name: "Satrlar", count: 2 }, { name: "DP", count: 1 }]);
  assert.equal(acceptanceLabel(problems[0]), "50% qabul");
  assert.equal(acceptanceLabel(problems[1]), "Hali yuborilmagan");
});
