// Pure helpers for the problems page: filtering, counting and labels.
// Each problem comes from GET /api/problems/; `course` is null for standalone problems,
// otherwise { track_slug, track_title, module_title, lesson_slug, lesson_title, is_required, locked }.

export const STANDALONE = "standalone";

const DIFFICULTY = {
  easy: ["easy", "oson"],
  medium: ["medium", "o'rtacha"],
  hard: ["hard", "qiyin"],
};

export function difficultyKey(value) {
  const v = String(value || "").toLowerCase();
  return Object.keys(DIFFICULTY).find((k) => DIFFICULTY[k].includes(v)) || "";
}

export function sectionOf(problem) {
  return problem.course ? problem.course.track_slug : STANDALONE;
}

export function kindOf(problem) {
  if (!problem.course) return "standalone";
  return problem.course.is_required ? "required" : "bonus";
}

export function matchesFilters(problem, f) {
  const q = (f.search || "").trim().toLowerCase();
  if (q) {
    const haystack = [
      problem.title_uz,
      problem.title_en,
      problem.slug,
      problem.course?.lesson_title,
      problem.course?.module_title,
      ...(problem.tags || []),
    ]
      .filter(Boolean)
      .join(" ")
      .toLowerCase();
    if (!haystack.includes(q)) return false;
  }
  if (f.difficulty && f.difficulty !== "all" && difficultyKey(problem.difficulty) !== f.difficulty) return false;
  if (f.section && f.section !== "all" && sectionOf(problem) !== f.section) return false;
  if (f.kind && f.kind !== "all" && kindOf(problem) !== f.kind) return false;
  if (f.status && f.status !== "all") {
    const solved = problem.user_status === "solved";
    if (f.status === "solved" && !solved) return false;
    if (f.status === "unsolved" && solved) return false;
  }
  if (f.tag && f.tag !== "all" && !(problem.tags || []).some((t) => t.toLowerCase() === f.tag.toLowerCase())) return false;
  return true;
}

// Sections in the order problems arrive (course order), standalone last, with counts.
export function sectionCounts(problems) {
  const order = [];
  const byKey = new Map();
  for (const p of problems) {
    const key = sectionOf(p);
    if (!byKey.has(key)) {
      byKey.set(key, { key, title: p.course ? p.course.track_title : "Mustaqil masalalar", count: 0, solved: 0 });
      order.push(key);
    }
    const s = byKey.get(key);
    s.count += 1;
    if (p.user_status === "solved") s.solved += 1;
  }
  order.sort((a, b) => (a === STANDALONE) - (b === STANDALONE));
  return order.map((k) => byKey.get(k));
}

export function tagCounts(problems) {
  const counts = new Map();
  for (const p of problems) for (const t of p.tags || []) counts.set(t, (counts.get(t) || 0) + 1);
  return [...counts.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).map(([name, count]) => ({ name, count }));
}

// Where a row should lead: a locked lesson problem goes to its lesson (which explains how to open it).
export function problemHref(problem) {
  if (problem.course?.locked) return `/learn/${problem.course.track_slug}/${problem.course.lesson_slug}`;
  return `/problems/${problem.slug}`;
}

export function acceptanceLabel(problem) {
  return problem.submission_count > 0 ? `${problem.acceptance_rate}% qabul` : "Hali yuborilmagan";
}
