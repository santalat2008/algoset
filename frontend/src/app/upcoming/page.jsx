"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Bell, CalendarClock, ExternalLink } from "lucide-react";
import { api } from "@/lib/api";
import { formatDuration, formatTashkent, timeUntil } from "@/lib/learn.mjs";

const FILTERS = [
  { id: "", label: "Barchasi" },
  { id: "codeforces", label: "Codeforces" },
  { id: "leetcode", label: "LeetCode" },
];

export default function UpcomingContestsPage() {
  const [platform, setPlatform] = useState("");
  const [contests, setContests] = useState(null);
  const [now, setNow] = useState(Date.now());

  useEffect(() => {
    setContests(null);
    api.getUpcomingContests(platform).then(setContests).catch(() => setContests([]));
  }, [platform]);

  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 60000);
    return () => clearInterval(t);
  }, []);

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-6">
      <header className="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div className="space-y-1">
          <h1 className="text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">Yaqinlashayotgan musobaqalar</h1>
          <p className="text-sm text-slate-600 dark:text-slate-400">Vaqtlar Toshkent vaqtida ko'rsatilgan.</p>
        </div>
        <Link href="/profile#accounts" className="inline-flex items-center gap-1.5 text-sm font-bold text-blue-600">
          <Bell className="w-4 h-4" /> Telegram eslatmalari
        </Link>
      </header>

      <div className="flex gap-2">
        {FILTERS.map((f) => (
          <button key={f.id} onClick={() => setPlatform(f.id)}
                  className={`px-3.5 py-1.5 rounded-xl text-xs font-bold ${platform === f.id ? "bg-blue-600 text-white" : "bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300"}`}>
            {f.label}
          </button>
        ))}
      </div>

      {!contests ? (
        <p className="text-sm text-slate-500">Yuklanmoqda...</p>
      ) : contests.length === 0 ? (
        <p className="text-sm text-slate-500">Hozircha rejalashtirilgan musobaqalar topilmadi.</p>
      ) : (
        <ul className="space-y-3">
          {contests.map((c) => (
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
                 className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-slate-200 dark:border-slate-700 text-xs font-bold text-slate-700 dark:text-slate-200 shrink-0">
                Ochish <ExternalLink className="w-3.5 h-3.5" />
              </a>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
