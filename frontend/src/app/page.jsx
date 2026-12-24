"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { ArrowRight, Award, BookOpen, CalendarClock, Code2, ExternalLink, Globe, Link2 } from "lucide-react";
import { api, AUTH_EVENT, hasStoredLogin } from "@/lib/api";
import { formatTashkent, timeUntil } from "@/lib/learn.mjs";

const number = (value) => (value == null ? "—" : value.toLocaleString("ru-RU"));

export default function HomePage() {
  const [stats, setStats] = useState(null);
  const [signedIn, setSignedIn] = useState(false);
  const [contests, setContests] = useState([]);
  const [leaders, setLeaders] = useState([]);

  useEffect(() => {
    const load = () => setSignedIn(hasStoredLogin());
    load();
    window.addEventListener(AUTH_EVENT, load);
    // Only real numbers are shown; if the server does not answer they stay as dashes.
    api.getStats().then(setStats).catch(() => {});
    api.getUpcomingContests().then((c) => setContests(c.slice(0, 3))).catch(() => {});
    api.getLeaderboard().then((r) => setLeaders(r.slice(0, 5))).catch(() => {});
    return () => window.removeEventListener(AUTH_EVENT, load);
  }, []);

  const catalog = stats?.catalog_counts || {};
  const actions = [
    {
      href: "/learn",
      icon: BookOpen,
      title: "Darslar",
      text: "Python noldan, keyin algoritmlar. Ketma-ket ochiladi.",
      count: stats && `${number(stats.tutorials_count)} dars`,
    },
    {
      href: "/problems",
      icon: Code2,
      title: "Masala yechish",
      text: "Kodni shu yerda yozing, natijani darhol ko'ring.",
      count: stats && `${number(stats.problems_count)} masala`,
    },
    {
      href: "/problems?source=robocontest",
      icon: Globe,
      title: "Robocontest",
      text: "O'zbekcha masalalar to'plami, qidiruv va daraja bilan.",
      count: catalog.robocontest && `${number(catalog.robocontest)} masala`,
    },
    {
      href: "/problems?source=codeforces",
      icon: Globe,
      title: "Codeforces",
      text: "Jahon arxivi: reyting bo'yicha tanlang yoki tasodifiy oling.",
      count: catalog.codeforces && `${number(catalog.codeforces)} masala`,
    },
  ];

  const counters = [
    ["Foydalanuvchilar", stats?.users_count],
    ["Tashrif buyuruvchilar", stats?.visitors_count],
    ["Jami masalalar", stats?.all_problems_count],
    ["Qabul qilingan yechimlar", stats?.solutions_count],
  ];

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-10 space-y-10">
      <section className="relative overflow-hidden rounded-[2rem] bg-blue-950 text-white px-6 sm:px-10 py-10 sm:py-14">
        <div className="girih absolute inset-0" aria-hidden="true" />
        <div className="relative max-w-2xl space-y-5">
          <h1 className="text-3xl sm:text-5xl font-extrabold tracking-tight leading-[1.1]">
            Dasturlashni o'zbek tilida <span className="text-amber-300">o'rganing va mashq qiling</span>
          </h1>
          <p className="text-blue-100 text-base sm:text-lg">
            Darsni o'qing, masalani yeching, natijani shu zahoti ko'ring. Bepul.
          </p>
          <div className="flex flex-wrap gap-3">
            <Link href="/learn" className="inline-flex items-center gap-2 px-6 py-3.5 rounded-2xl bg-amber-400 hover:bg-amber-300 text-slate-900 font-bold">
              {signedIn ? "Darsni davom ettirish" : "Darsni boshlash"} <ArrowRight className="w-4 h-4" />
            </Link>
            <Link href="/problems" className="inline-flex items-center gap-2 px-6 py-3.5 rounded-2xl border border-white/30 hover:bg-white/10 font-bold">
              Masala yechish
            </Link>
          </div>
        </div>
        <dl className="relative mt-10 grid grid-cols-2 sm:grid-cols-4 gap-px rounded-2xl overflow-hidden bg-white/15">
          {counters.map(([label, value]) => (
            <div key={label} className="bg-blue-950/80 px-4 py-3">
              <dt className="text-[11px] text-blue-200">{label}</dt>
              <dd className="text-2xl font-extrabold tabular-nums">{number(value)}</dd>
            </div>
          ))}
        </dl>
      </section>

      <section className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4" aria-label="Bo'limlar">
        {actions.map((a) => (
          <Link key={a.title} href={a.href} className="group flex flex-col gap-3 p-5 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 hover:border-blue-500 hover:-translate-y-0.5 transition-all">
            <span className="w-11 h-11 rounded-2xl bg-blue-600 text-white flex items-center justify-center">
              <a.icon className="w-5 h-5" />
            </span>
            <span className="text-lg font-bold text-slate-900 dark:text-white">{a.title}</span>
            <span className="text-sm text-slate-600 dark:text-slate-400 flex-1">{a.text}</span>
            <span className="flex items-center justify-between text-sm font-bold text-blue-600">
              {a.count || "Ochish"} <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </span>
          </Link>
        ))}
      </section>

      <section className="grid lg:grid-cols-2 gap-4">
        <div className="p-5 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-3">
          <div className="flex items-center justify-between">
            <h2 className="font-bold flex items-center gap-2 text-slate-900 dark:text-white">
              <CalendarClock className="w-4 h-4 text-blue-600" /> Yaqin musobaqalar
            </h2>
            <Link href="/contests" className="text-xs font-bold text-blue-600">Barchasi</Link>
          </div>
          {contests.length === 0 ? (
            <p className="text-sm text-slate-500">Hozircha rejalashtirilgan musobaqa yo'q.</p>
          ) : (
            contests.map((c) => (
              <a key={c.id} href={c.url} target="_blank" rel="noopener noreferrer" className="flex items-center gap-3 py-2 border-t border-slate-100 dark:border-slate-800">
                <span className="flex-1 min-w-0">
                  <span className="block text-sm font-semibold truncate text-slate-900 dark:text-white">{c.name}</span>
                  <span className="block text-xs text-slate-500" suppressHydrationWarning>{c.platform_name} · {formatTashkent(c.start_time)}</span>
                </span>
                <span className="text-xs font-bold text-amber-600 shrink-0" suppressHydrationWarning>{timeUntil(c.start_time, Date.now())}</span>
                <ExternalLink className="w-4 h-4 text-slate-400 shrink-0" />
              </a>
            ))
          )}
        </div>

        <div className="p-5 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-3">
          <div className="flex items-center justify-between">
            <h2 className="font-bold flex items-center gap-2 text-slate-900 dark:text-white">
              <Award className="w-4 h-4 text-amber-500" /> Yetakchilar
            </h2>
            <Link href="/ratings" className="text-xs font-bold text-blue-600">Barchasi</Link>
          </div>
          {leaders.length === 0 ? (
            <p className="text-sm text-slate-500">Hali hech kim ball to'plamagan. Birinchi bo'ling.</p>
          ) : (
            leaders.map((r) => (
              <div key={r.username} className="flex items-center gap-3 py-2 border-t border-slate-100 dark:border-slate-800 text-sm">
                <span className="w-6 font-mono text-slate-500">{r.rank}</span>
                <span className="flex-1 font-semibold truncate text-slate-900 dark:text-white">{r.username}</span>
                <span className="font-bold text-blue-600">{r.points} ball</span>
              </div>
            ))
          )}
          <Link href="/profile#accounts" className="inline-flex items-center gap-2 text-sm font-bold text-blue-600">
            <Link2 className="w-4 h-4" /> Codeforces va Robocontest akkauntini bog'lash
          </Link>
        </div>
      </section>
    </div>
  );
}
