"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { ArrowRight, Bell, CalendarClock, ExternalLink, Trophy } from "lucide-react";
import { api } from "@/lib/api";
import { formatDuration, formatTashkent, timeUntil } from "@/lib/learn.mjs";

const FILTERS = [
  { id: "", label: "Barchasi" },
  { id: "codeforces", label: "Codeforces" },
  { id: "leetcode", label: "LeetCode" },
];

const STATUS = { upcoming: "Kutilayotgan", ongoing: "Davom etmoqda", past: "Yakunlangan" };

export default function ContestsPage() {
  const [platform, setPlatform] = useState("");
  const [external, setExternal] = useState(null);
  const [own, setOwn] = useState([]);
  const [now, setNow] = useState(Date.now());

  useEffect(() => {
    api.getContests()
      .then((d) => setOwn(Array.isArray(d) ? d : d.results || []))
      .catch(() => {});
    const t = setInterval(() => setNow(Date.now()), 60000);
    return () => clearInterval(t);
  }, []);

  useEffect(() => {
    setExternal(null);
    api.getUpcomingContests(platform).then(setExternal).catch(() => setExternal([]));
  }, [platform]);

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      <header className="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div className="space-y-1">
          <h1 className="text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">Musobaqalar</h1>
          <p className="text-sm text-slate-600 dark:text-slate-400">Vaqtlar Toshkent vaqtida.</p>
        </div>
        <Link href="/profile#accounts" className="inline-flex items-center gap-1.5 text-sm font-bold text-blue-600">
          <Bell className="w-4 h-4" /> Telegram eslatmalari
        </Link>
      </header>

      {own.length > 0 && (
        <section className="space-y-3">
          <h2 className="font-bold text-slate-900 dark:text-white">AlgoSet musobaqalari</h2>
          {own.map((c) => (
            <Link key={c.slug} href={`/contests/${c.slug}`} className="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 hover:border-blue-500 flex items-center gap-3">
              <Trophy className="w-5 h-5 text-amber-500 shrink-0" />
              <span className="flex-1 min-w-0">
                <span className="block font-semibold text-sm text-slate-900 dark:text-white truncate">{c.title_uz || c.title_en}</span>
                <span className="block text-xs text-slate-500" suppressHydrationWarning>{formatTashkent(c.start_time)} · {STATUS[c.status]}</span>
              </span>
              <ArrowRight className="w-4 h-4 text-slate-400" />
            </Link>
          ))}
        </section>
      )}

      <section className="space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h2 className="font-bold text-slate-900 dark:text-white">Xalqaro musobaqalar</h2>
          <div className="flex gap-2">
            {FILTERS.map((f) => (
              <button key={f.id} onClick={() => setPlatform(f.id)}
                      className={`px-3.5 py-1.5 rounded-xl text-xs font-bold ${platform === f.id ? "bg-blue-600 text-white" : "bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300"}`}>
                {f.label}
              </button>
            ))}
          </div>
        </div>

        {!external ? (
          <p className="text-sm text-slate-500">Yuklanmoqda...</p>
        ) : external.length === 0 ? (
          <p className="text-sm text-slate-500">Hozircha rejalashtirilgan musobaqalar topilmadi.</p>
        ) : (
          <ul className="space-y-3">
            {external.map((c) => (
              <li key={c.id} className="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 flex flex-col sm:flex-row sm:items-center gap-3">
                <CalendarClock className="w-5 h-5 text-blue-600 shrink-0 hidden sm:block" />
                <div className="flex-1 min-w-0">
                  <p className="font-semibold text-sm text-slate-900 dark:text-white">{c.name}</p>
                  <p className="text-xs text-slate-500 mt-0.5" suppressHydrationWarning>
                    {c.platform_name} · {formatTashkent(c.start_time)} · {formatDuration(c.duration_seconds)}
                  </p>
                </div>
                <span className="text-xs font-bold text-amber-600 shrink-0" suppressHydrationWarning>{timeUntil(c.start_time, now)}</span>
                <a href={c.url} target="_blank" rel="noopener noreferrer"
                   className="inline-flex items-center justify-center gap-1.5 px-3 py-1.5 rounded-xl border border-slate-200 dark:border-slate-700 text-xs font-bold text-slate-700 dark:text-slate-200 shrink-0">
                  Ochish <ExternalLink className="w-3.5 h-3.5" />
                </a>
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
