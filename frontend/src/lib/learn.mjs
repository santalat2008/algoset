// Pure helpers for the learning flow. No React, no fetch: unit-tested with node --test.

export const FINAL_STATUSES = [
  "Accepted",
  "Wrong Answer",
  "Runtime Error",
  "Time Limit Exceeded",
  "Memory Limit Exceeded",
  "Compilation Error",
  "Internal Error",
];

export const STATUS_LABELS = {
  Pending: "Navbatda",
  Running: "Tekshirilmoqda",
  Accepted: "Qabul qilindi",
  "Wrong Answer": "Noto'g'ri javob",
  "Runtime Error": "Ijro xatosi",
  "Time Limit Exceeded": "Vaqt chegarasi oshdi",
  "Memory Limit Exceeded": "Xotira chegarasi oshdi",
  "Compilation Error": "Kompilyatsiya xatosi",
  "Internal Error": "Tizim xatosi",
};

export function isFinalStatus(status) {
  return FINAL_STATUSES.includes(status);
}

export function statusLabel(status) {
  return STATUS_LABELS[status] || status || "";
}

export function statusTone(status) {
  if (status === "Accepted") return "success";
  if (status === "Pending" || status === "Running") return "pending";
  return "error";
}

const sleepMs = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

/**
 * Poll a submission until its verdict is final.
 * fetchSubmission(id) -> Promise<submission>; onUpdate(sub) is called on every poll.
 * Backs off from `interval` up to 3 s; gives up after `timeoutMs` (returns the last state).
 */
export async function pollSubmission(fetchSubmission, id, { interval = 700, timeoutMs = 120000, onUpdate, sleep = sleepMs } = {}) {
  let delay = interval;
  let waited = 0;
  let last = null;
  for (;;) {
    last = await fetchSubmission(id);
    if (onUpdate) onUpdate(last);
    if (last && (last.is_final || isFinalStatus(last.status))) return last;
    if (waited >= timeoutMs) return last;
    await sleep(delay);
    waited += delay;
    delay = Math.min(Math.round(delay * 1.5), 3000);
  }
}

export const LESSON_STATES = {
  completed: { label: "Tugallangan", tone: "success" },
  unlocked: { label: "Ochiq", tone: "active" },
  locked: { label: "Yopiq", tone: "muted" },
};

export function lessonStateMeta(state) {
  return LESSON_STATES[state] || LESSON_STATES.locked;
}

export function trackProgress(track) {
  const lessons = (track?.modules || []).flatMap((m) => m.lessons || []);
  const done = lessons.filter((l) => l.state === "completed").length;
  const total = lessons.length;
  return { done, total, percent: total ? Math.round((done / total) * 100) : 0 };
}

/** The lesson a learner should open next: first unlocked-but-not-completed lesson. */
export function nextLesson(track) {
  const lessons = (track?.modules || []).flatMap((m) => m.lessons || []);
  return lessons.find((l) => l.state === "unlocked") || null;
}

export const DIFFICULTY_LABELS = { Easy: "Oson", Medium: "O'rta", Hard: "Qiyin" };

export function difficultyLabel(d) {
  return DIFFICULTY_LABELS[d] || d || "";
}

export const PLATFORM_NAMES = { codeforces: "Codeforces", leetcode: "LeetCode", robocontest: "Robocontest" };

export function platformName(p) {
  return PLATFORM_NAMES[p] || p;
}

const TASHKENT = "Asia/Tashkent";

/** "21.12.2026, 19:35" in Tashkent time. */
export function formatTashkent(iso) {
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return "";
  const parts = new Intl.DateTimeFormat("en-GB", {
    timeZone: TASHKENT, day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit", hour12: false,
  }).formatToParts(d);
  const get = (t) => parts.find((p) => p.type === t)?.value || "";
  return `${get("day")}.${get("month")}.${get("year")}, ${get("hour")}:${get("minute")}`;
}

export function formatDuration(seconds) {
  const total = Math.max(0, Math.round((seconds || 0) / 60));
  const h = Math.floor(total / 60);
  const m = total % 60;
  if (h && m) return `${h} soat ${m} daqiqa`;
  if (h) return `${h} soat`;
  return `${m} daqiqa`;
}

/** "2 kun 3 soat", "45 daqiqa", "boshlandi" */
export function timeUntil(iso, now = Date.now()) {
  const diff = Math.floor((new Date(iso).getTime() - now) / 60000);
  if (diff <= 0) return "boshlandi";
  const days = Math.floor(diff / 1440);
  const hours = Math.floor((diff % 1440) / 60);
  const mins = diff % 60;
  if (days) return hours ? `${days} kun ${hours} soat` : `${days} kun`;
  if (hours) return mins ? `${hours} soat ${mins} daqiqa` : `${hours} soat`;
  return `${mins} daqiqa`;
}
