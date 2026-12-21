"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { ArrowLeft, ArrowRight, CheckCircle2, Circle, Lock } from "lucide-react";
import { api } from "@/lib/api";
import { nextLesson, trackProgress } from "@/lib/learn.mjs";

function StateIcon({ state }) {
  if (state === "completed") return <CheckCircle2 className="w-5 h-5 text-emerald-500 shrink-0" />;
  if (state === "unlocked") return <Circle className="w-5 h-5 text-blue-600 shrink-0" />;
  return <Lock className="w-4 h-4 text-slate-400 shrink-0 mx-0.5" />;
}

export default function TrackPage() {
  const { track: slug } = useParams();
  const [track, setTrack] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api.getTrack(slug).then(setTrack).catch((e) => setError(e.message || "Yo'nalish topilmadi."));
  }, [slug]);

  if (error) {
    return <div className="max-w-4xl mx-auto px-4 py-10 text-rose-600 text-sm">{error}</div>;
  }
  if (!track) {
    return <div className="max-w-4xl mx-auto px-4 py-10 text-slate-500 text-sm">Yuklanmoqda...</div>;
  }

  const progress = trackProgress(track);
  const next = nextLesson(track);

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8">
      <Link href="/learn" className="inline-flex items-center gap-1.5 text-sm text-slate-500 hover:text-blue-600">
        <ArrowLeft className="w-4 h-4" /> Barcha yo'nalishlar
      </Link>

      <header className="p-6 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-4">
        <div>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-slate-900 dark:text-white">{track.title}</h1>
          <p className="text-slate-600 dark:text-slate-400 mt-1">{track.description}</p>
        </div>
        <div className="space-y-1.5">
          <div className="flex justify-between text-xs font-semibold text-slate-500">
            <span>{progress.done}/{progress.total} dars tugallangan</span>
            <span>{progress.percent}%</span>
          </div>
          <div className="h-2 rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
            <div className="h-full bg-blue-600 rounded-full" style={{ width: `${progress.percent}%` }} />
          </div>
        </div>
        {!track.is_unlocked ? (
          <p className="text-sm text-amber-700 dark:text-amber-400 bg-amber-50 dark:bg-amber-950/40 rounded-xl px-4 py-2.5">
            Bu yo'nalish avvalgi yo'nalish to'liq tugatilgandan keyin ochiladi.{" "}
            {track.requires_track && <Link href={`/learn/${track.requires_track}`} className="underline font-semibold">O'sha yo'nalishga o'tish</Link>}
          </p>
        ) : next ? (
          <Link
            href={`/learn/${track.slug}/${next.slug}`}
            className="inline-flex items-center gap-2 px-5 py-2.5 rounded-2xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-bold shadow-md shadow-blue-500/20"
          >
            {progress.done ? "Davom ettirish" : "Boshlash"}: {next.title} <ArrowRight className="w-4 h-4" />
          </Link>
        ) : null}
      </header>

      <div className="space-y-5">
        {track.modules.map((m) => (
          <section key={m.slug} className="rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 overflow-hidden">
            <h2 className="px-5 py-3.5 text-sm font-bold text-slate-900 dark:text-white bg-slate-50 dark:bg-slate-800/50 border-b border-slate-200 dark:border-slate-800">
              {m.order}-bo'lim. {m.title}
            </h2>
            <ul className="divide-y divide-slate-100 dark:divide-slate-800">
              {m.lessons.map((l) => {
                const locked = l.state === "locked";
                const row = (
                  <div className={`flex items-center gap-3 px-5 py-3.5 ${locked ? "opacity-60" : "hover:bg-slate-50 dark:hover:bg-slate-800/40"}`}>
                    <StateIcon state={l.state} />
                    <span className="flex-1 text-sm font-medium text-slate-800 dark:text-slate-200">{l.title}</span>
                    {l.required_total > 0 && (
                      <span className="text-xs font-mono text-slate-500">{l.required_solved}/{l.required_total}</span>
                    )}
                  </div>
                );
                return (
                  <li key={l.slug}>
                    {locked ? row : <Link href={`/learn/${track.slug}/${l.slug}`}>{row}</Link>}
                  </li>
                );
              })}
            </ul>
          </section>
        ))}
      </div>
    </div>
  );
}
