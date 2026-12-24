"use client";

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { ArrowLeft, ArrowRight, BookCheck, CheckCircle2, Circle, ExternalLink, Link2, Lock, RefreshCw, Star } from "lucide-react";
import { api, AUTH_EVENT, hasStoredLogin } from "@/lib/api";
import { difficultyLabel, platformName } from "@/lib/learn.mjs";

const DIFF_COLORS = {
  Easy: "text-emerald-600 bg-emerald-50 dark:bg-emerald-950/40",
  Medium: "text-amber-600 bg-amber-50 dark:bg-amber-950/40",
  Hard: "text-rose-600 bg-rose-50 dark:bg-rose-950/40",
};

function Badge({ children, className = "" }) {
  return <span className={`text-[11px] font-bold px-2 py-0.5 rounded-full ${className}`}>{children}</span>;
}

function ProblemRow({ item, trackSlug, lessonSlug, onChecked }) {
  const [checking, setChecking] = useState(false);
  const [message, setMessage] = useState("");

  async function check() {
    setChecking(true);
    setMessage("");
    try {
      const res = await api.checkExternalProblem(item.id);
      if (res.solved) {
        setMessage(res.new ? `Tasdiqlandi! +${res.points} ball` : "Allaqachon hisoblangan.");
        onChecked();
      } else {
        setMessage(`${platformName(item.platform)}'da qabul qilingan yechim topilmadi. Yechib bo'lgach qayta tekshiring.`);
      }
    } catch (e) {
      setMessage(e.message);
    } finally {
      setChecking(false);
    }
  }

  const isExternal = item.kind === "external";
  const diff = item.difficulty;
  return (
    <li className="p-4 flex flex-col sm:flex-row sm:items-center gap-3">
      <div className="flex items-start gap-3 flex-1 min-w-0">
        {item.solved ? <CheckCircle2 className="w-5 h-5 text-emerald-500 shrink-0 mt-0.5" /> : <Circle className="w-5 h-5 text-slate-300 dark:text-slate-600 shrink-0 mt-0.5" />}
        <div className="min-w-0 space-y-1">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-semibold text-sm text-slate-900 dark:text-white">{item.title}</span>
            {isExternal && <Badge className="text-blue-700 bg-blue-50 dark:bg-blue-950/50 dark:text-blue-300">{platformName(item.platform)} {item.external_id}</Badge>}
            {diff && <Badge className={DIFF_COLORS[diff] || "bg-slate-100 text-slate-600"}>{difficultyLabel(diff)}</Badge>}
            {item.rating && <Badge className="bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300">{item.rating}</Badge>}
            <Badge className="bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300">+{item.points} ball</Badge>
          </div>
          {isExternal && !item.account_linked && (
            <p className="text-xs text-amber-700 dark:text-amber-400">
              Tasdiqlash uchun <Link href="/profile#accounts" className="underline font-semibold">{platformName(item.platform)} akkauntingizni bog'lang</Link>.
            </p>
          )}
          {message && <p className="text-xs text-slate-600 dark:text-slate-400">{message}</p>}
        </div>
      </div>
      <div className="flex items-center gap-2 shrink-0">
        {isExternal ? (
          <>
            <a href={item.url} target="_blank" rel="noopener noreferrer"
               className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-slate-200 dark:border-slate-700 text-xs font-bold text-slate-700 dark:text-slate-200 hover:bg-slate-50 dark:hover:bg-slate-800">
              Ochish <ExternalLink className="w-3.5 h-3.5" />
            </a>
            {!item.solved && (
              <button onClick={check} disabled={checking || !item.account_linked}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white text-xs font-bold">
                <RefreshCw className={`w-3.5 h-3.5 ${checking ? "animate-spin" : ""}`} /> Tekshirish
              </button>
            )}
          </>
        ) : (
          <Link href={`/problems/${item.slug}?track=${trackSlug}&lesson=${lessonSlug}`}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold">
            {item.solved ? "Qayta ochish" : "Yechish"} <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        )}
      </div>
    </li>
  );
}

export default function LessonPage() {
  const { track: trackSlug, lesson: slug } = useParams();
  const [lesson, setLesson] = useState(null);
  const [locked, setLocked] = useState(null);
  const [error, setError] = useState("");
  const [loggedIn, setLoggedIn] = useState(false);
  const [marking, setMarking] = useState(false);

  const load = useCallback(() => {
    api.getCourseLesson(slug)
      .then((data) => { setLesson(data); setLocked(null); })
      .catch((e) => {
        if (e.status === 403 && e.data?.locked) setLocked(e.data);
        else setError(e.message || "Dars topilmadi.");
      });
  }, [slug]);

  useEffect(() => {
    const sync = () => {
      setLoggedIn(hasStoredLogin());
      load();
    };
    sync();
    window.addEventListener(AUTH_EVENT, sync);
    return () => window.removeEventListener(AUTH_EVENT, sync);
  }, [load]);

  async function markRead() {
    setMarking(true);
    try {
      await api.markLessonRead(slug);
      load();
    } catch (e) {
      setError(e.message);
    } finally {
      setMarking(false);
    }
  }

  if (locked) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-16 text-center space-y-4">
        <div className="w-14 h-14 mx-auto rounded-2xl bg-slate-100 dark:bg-slate-800 flex items-center justify-center">
          <Lock className="w-7 h-7 text-slate-500" />
        </div>
        <h1 className="text-xl font-bold text-slate-900 dark:text-white">{locked.title}</h1>
        <p className="text-slate-600 dark:text-slate-400 text-sm">{locked.detail}</p>
        <div className="flex justify-center gap-3">
          {locked.previous_lesson && (
            <Link href={`/learn/${trackSlug}/${locked.previous_lesson}`} className="px-4 py-2 rounded-xl bg-blue-600 text-white text-sm font-bold">
              Oldingi darsga o'tish
            </Link>
          )}
          {locked.required_track && (
            <Link href={`/learn/${locked.required_track}`} className="px-4 py-2 rounded-xl bg-blue-600 text-white text-sm font-bold">
              Avvalgi yo'nalish
            </Link>
          )}
          <Link href={`/learn/${trackSlug}`} className="px-4 py-2 rounded-xl border border-slate-200 dark:border-slate-700 text-sm font-bold">
            Kurs xaritasi
          </Link>
        </div>
      </div>
    );
  }
  if (error && !lesson) return <div className="max-w-4xl mx-auto px-4 py-10 text-rose-600 text-sm">{error}</div>;
  if (!lesson) return <div className="max-w-4xl mx-auto px-4 py-10 text-slate-500 text-sm">Yuklanmoqda...</div>;

  const required = lesson.problems.filter((p) => p.is_required);
  const bonus = lesson.problems.filter((p) => !p.is_required);
  const completed = lesson.state === "completed";
  const nextUp = lesson.next_lesson && lesson.next_lesson.state !== "locked" ? lesson.next_lesson : null;
  const toSolve = required.find((p) => !p.solved && p.kind === "internal");
  const primary = "inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-2xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-bold";

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      <div className="flex items-center justify-between gap-3 text-sm">
        <Link href={`/learn/${trackSlug}`} className="inline-flex items-center gap-1.5 text-slate-500 hover:text-blue-600">
          <ArrowLeft className="w-4 h-4" /> {lesson.track_title}
        </Link>
        <span className="text-xs text-slate-500">{lesson.module_order}-bo'lim · {lesson.module}</span>
      </div>

      <article className="lesson-body p-6 sm:p-8 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-slate-800 dark:text-slate-200"
               dangerouslySetInnerHTML={{ __html: lesson.body_html }} />

      <section className="p-5 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 flex flex-col sm:flex-row sm:items-center gap-4">
        <div className="flex-1 space-y-1">
          <p className="font-bold text-slate-900 dark:text-white flex items-center gap-2">
            {completed ? <><CheckCircle2 className="w-5 h-5 text-emerald-500" /> Dars tugallangan</> : "Darsni tugatish"}
          </p>
          <p className="text-sm text-slate-600 dark:text-slate-400">
            {completed
              ? "Keyingi dars ochiq."
              : `Darsni o'qing${lesson.required_total ? ` va ${lesson.required_total} ta majburiy masalani yeching (${lesson.required_solved}/${lesson.required_total})` : ""}.`}
          </p>
        </div>
        {!loggedIn ? (
          <div className="flex flex-col sm:items-end gap-2">
            {toSolve && (
              <Link href={`/problems/${toSolve.slug}?track=${trackSlug}&lesson=${slug}`} className={primary}>
                Masalani yechish <ArrowRight className="w-4 h-4" />
              </Link>
            )}
            <p className="text-sm text-slate-500">Natijangiz saqlanishi uchun tizimga kiring.</p>
          </div>
        ) : !lesson.is_read ? (
          <button onClick={markRead} disabled={marking}
                  className="inline-flex items-center gap-2 px-5 py-2.5 rounded-2xl bg-blue-600 hover:bg-blue-700 disabled:opacity-60 text-white text-sm font-bold">
            <BookCheck className="w-4 h-4" /> O'qib chiqdim
          </button>
        ) : completed && nextUp ? (
          <Link href={`/learn/${trackSlug}/${nextUp.slug}`} className={primary}>
            Keyingi dars <ArrowRight className="w-4 h-4" />
          </Link>
        ) : toSolve ? (
          <Link href={`/problems/${toSolve.slug}?track=${trackSlug}&lesson=${slug}`} className={primary}>
            Masalani yechish <ArrowRight className="w-4 h-4" />
          </Link>
        ) : (
          <span className="inline-flex items-center gap-1.5 text-sm font-semibold text-emerald-600"><BookCheck className="w-4 h-4" /> O'qilgan</span>
        )}
      </section>

      {required.length > 0 && (
        <section className="rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 overflow-hidden">
          <h2 className="px-5 py-3.5 font-bold text-sm text-slate-900 dark:text-white border-b border-slate-200 dark:border-slate-800">
            Majburiy masalalar ({lesson.required_solved}/{lesson.required_total})
          </h2>
          <ul className="divide-y divide-slate-100 dark:divide-slate-800">
            {required.map((p) => <ProblemRow key={`${p.kind}-${p.slug || p.id}`} item={p} trackSlug={trackSlug} lessonSlug={slug} onChecked={load} />)}
          </ul>
        </section>
      )}

      {bonus.length > 0 && (
        <section className="rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 overflow-hidden">
          <h2 className="px-5 py-3.5 font-bold text-sm text-slate-900 dark:text-white border-b border-slate-200 dark:border-slate-800 flex items-center gap-2">
            <Star className="w-4 h-4 text-amber-500" /> Bonus masalalar
          </h2>
          <ul className="divide-y divide-slate-100 dark:divide-slate-800">
            {bonus.map((p) => <ProblemRow key={`${p.kind}-${p.slug || p.id}`} item={p} trackSlug={trackSlug} lessonSlug={slug} onChecked={load} />)}
          </ul>
        </section>
      )}

      {lesson.problems.some((p) => p.kind === "external" && !p.account_linked) && (
        <p className="text-xs text-slate-500 flex items-center gap-1.5">
          <Link2 className="w-3.5 h-3.5" /> Tashqi masalalar bog'langan akkaunt orqali platformaning API'si bilan tasdiqlanadi.
        </p>
      )}

      <nav className="flex justify-between gap-3">
        {lesson.previous_lesson ? (
          <Link href={`/learn/${trackSlug}/${lesson.previous_lesson.slug}`} className="inline-flex items-center gap-1.5 text-sm text-slate-600 dark:text-slate-400 hover:text-blue-600">
            <ArrowLeft className="w-4 h-4" /> {lesson.previous_lesson.title}
          </Link>
        ) : <span />}
        {lesson.next_lesson && (
          lesson.next_lesson.state === "locked" ? (
            <span className="inline-flex items-center gap-1.5 text-sm text-slate-400"><Lock className="w-4 h-4" /> {lesson.next_lesson.title}</span>
          ) : (
            <Link href={`/learn/${trackSlug}/${lesson.next_lesson.slug}`} className="inline-flex items-center gap-1.5 text-sm font-bold text-blue-600">
              {lesson.next_lesson.title} <ArrowRight className="w-4 h-4" />
            </Link>
          )
        )}
      </nav>
    </div>
  );
}
