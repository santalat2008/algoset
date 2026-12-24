"use client";

import { useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { ArrowLeft, ArrowRight, CheckCircle2, ChevronLeft, ChevronRight } from "lucide-react";
import { api, hasStoredLogin } from "@/lib/api";

const lessonHref = (lesson) => `/learn/${lesson.track_slug}/${lesson.slug}`;

function problemHref(slug, lesson) {
  return lesson ? `/problems/${slug}?track=${lesson.track_slug}&lesson=${lesson.slug}` : `/problems/${slug}`;
}

const STEP = "inline-flex items-center gap-1 px-2.5 py-1.5 rounded-lg text-xs font-bold border";
const STEP_ON = "border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800";
const STEP_OFF = "border-transparent text-slate-300 dark:text-slate-700 cursor-default";

function Step({ target, lesson, label, children }) {
  return target ? (
    <Link href={problemHref(target.slug, lesson)} title={target.title} aria-label={`${label}: ${target.title}`} className={`${STEP} ${STEP_ON}`}>
      {children}
    </Link>
  ) : (
    <span aria-disabled="true" className={`${STEP} ${STEP_OFF}`}>{children}</span>
  );
}

/** Always-visible bar: back to the lesson or list, and previous / next problem. */
export function ProblemNav({ neighbors, backLink }) {
  const lesson = neighbors?.lesson;
  return (
    <nav className="flex items-center justify-between gap-3 px-3 py-1.5 bg-white dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800">
      <Link href={backLink || "/problems"} className="min-w-0 inline-flex items-center gap-1.5 text-xs font-semibold text-slate-600 dark:text-slate-300 hover:text-blue-600">
        <ArrowLeft className="w-4 h-4 shrink-0" />
        <span className="truncate">{lesson ? lesson.title : backLink ? "Darsga qaytish" : "Masalalar ro'yxati"}</span>
      </Link>
      {neighbors?.index && (
        <div className="flex items-center gap-2 shrink-0">
          <Step target={neighbors.previous} lesson={lesson} label="Oldingi masala">
            <ChevronLeft className="w-4 h-4" /> <span className="hidden sm:inline">Oldingi</span>
          </Step>
          <span className="text-xs font-mono text-slate-500">{neighbors.index}/{neighbors.total}</span>
          <Step target={neighbors.next} lesson={lesson} label="Keyingi masala">
            <span className="hidden sm:inline">Keyingi</span> <ChevronRight className="w-4 h-4" />
          </Step>
        </div>
      )}
    </nav>
  );
}

const PRIMARY = "inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white text-emerald-800 hover:bg-emerald-50 text-xs font-bold disabled:opacity-60";
const SECONDARY = "inline-flex items-center gap-1.5 px-3 py-2 rounded-xl border border-white/50 hover:bg-white/10 text-white text-xs font-bold disabled:opacity-60";

/** Shown after an accepted submission: one click to whatever comes next. */
export function SolvedBar({ neighbors }) {
  const router = useRouter();
  const [finishing, setFinishing] = useState(false);
  const [error, setError] = useState("");
  const lesson = neighbors?.lesson;
  const next = neighbors?.next;
  const requiredDone = lesson && lesson.required_solved >= lesson.required_total;
  const following = lesson?.next_lesson;
  // A lesson finishes once it is marked as read and its required problems are solved.
  const canFinish = requiredDone && !lesson.completed && !lesson.is_read && hasStoredLogin();

  async function finishLesson() {
    setFinishing(true);
    setError("");
    try {
      await api.markLessonRead(lesson.slug);
      router.push(following ? `/learn/${lesson.track_slug}/${following.slug}` : `/learn/${lesson.track_slug}`);
    } catch (e) {
      setError(e.message || "Xatolik yuz berdi.");
      setFinishing(false);
    }
  }

  let lessonStep = null;
  const style = next ? SECONDARY : PRIMARY;
  if (lesson?.completed) {
    lessonStep = (
      <Link href={following ? `/learn/${lesson.track_slug}/${following.slug}` : `/learn/${lesson.track_slug}`} className={style}>
        {following ? "Keyingi dars" : "Kurs xaritasi"} <ArrowRight className="w-3.5 h-3.5" />
      </Link>
    );
  } else if (canFinish) {
    lessonStep = (
      <button onClick={finishLesson} disabled={finishing} className={style}>
        {following ? "Darsni tugatib, keyingisiga o'tish" : "Darsni tugatish"} <ArrowRight className="w-3.5 h-3.5" />
      </button>
    );
  } else if (lesson && !next) {
    lessonStep = (
      <Link href={lessonHref(lesson)} className={style}>Darsga qaytish <ArrowRight className="w-3.5 h-3.5" /></Link>
    );
  }

  return (
    <div role="status" className="flex flex-wrap items-center justify-between gap-2 px-4 py-2.5 bg-emerald-600 text-white">
      <span className="inline-flex items-center gap-2 text-sm font-bold">
        <CheckCircle2 className="w-5 h-5" /> To'g'ri yechim!
      </span>
      <div className="flex flex-wrap items-center gap-2">
        {error && <span className="text-xs">{error}</span>}
        {lessonStep}
        {next && (
          <Link href={problemHref(next.slug, lesson)} className={PRIMARY}>
            Keyingi masala <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        )}
        {!next && !lesson && (
          <Link href="/problems" className={PRIMARY}>Boshqa masalalar <ArrowRight className="w-3.5 h-3.5" /></Link>
        )}
      </div>
    </div>
  );
}
