"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Award, Info, Link2 } from "lucide-react";
import { api, AUTH_EVENT, hasStoredLogin } from "@/lib/api";
import { platformName } from "@/lib/learn.mjs";

function MyRating() {
  const [data, setData] = useState(null);
  const [loggedIn, setLoggedIn] = useState(false);

  useEffect(() => {
    const load = () => {
      const signedIn = hasStoredLogin();
      setLoggedIn(signedIn);
      setData(null);
      if (signedIn) api.getMyRating().then(setData).catch(() => {});
    };
    load();
    window.addEventListener(AUTH_EVENT, load);
    return () => window.removeEventListener(AUTH_EVENT, load);
  }, []);

  if (!loggedIn) {
    return <p className="text-sm text-slate-500">Shaxsiy reytingingizni ko'rish uchun tizimga kiring.</p>;
  }
  if (!data) return <p className="text-sm text-slate-500">Yuklanmoqda...</p>;

  return (
    <div className="grid sm:grid-cols-3 gap-4">
      <div className="p-5 rounded-2xl bg-blue-600 text-white space-y-1">
        <p className="text-xs font-semibold opacity-80">Umumiy reyting</p>
        <p className="text-3xl font-extrabold">{data.combined ?? "—"}</p>
        <p className="text-xs opacity-80">Codeforces shkalasida</p>
      </div>
      <div className="p-5 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-1">
        <p className="text-xs font-semibold text-slate-500">Algo Set ballari</p>
        <p className="text-3xl font-extrabold text-slate-900 dark:text-white">{data.points}</p>
        <p className="text-xs text-slate-500">Yechilgan masalalar uchun</p>
      </div>
      <div className="p-5 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-2">
        <p className="text-xs font-semibold text-slate-500">Platformalar</p>
        {data.parts.length === 0 ? (
          <Link href="/profile#accounts" className="inline-flex items-center gap-1.5 text-sm font-bold text-blue-600">
            <Link2 className="w-4 h-4" /> Akkaunt bog'lash
          </Link>
        ) : (
          data.parts.map((p) => (
            <div key={p.platform} className="flex justify-between text-sm">
              <span className="text-slate-600 dark:text-slate-300">{platformName(p.platform)} ({p.handle})</span>
              <span className="font-bold text-slate-900 dark:text-white">{p.rating} → {p.cf_equivalent}</span>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default function RatingsPage() {
  const [rows, setRows] = useState(null);

  useEffect(() => {
    api.getLeaderboard().then(setRows).catch(() => setRows([]));
  }, []);

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8">
      <header className="space-y-2">
        <h1 className="text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">Reyting</h1>
        <p className="text-sm text-slate-600 dark:text-slate-400 max-w-2xl flex gap-2">
          <Info className="w-4 h-4 shrink-0 mt-0.5" />
          O'rin Algo Set ballari bo'yicha belgilanadi. "Reyting" ustuni — tasdiqlangan Codeforces va LeetCode reytinglarining
          o'rtachasi (LeetCode taxminiy jadval bilan Codeforces shkalasiga o'tkaziladi).
        </p>
      </header>

      <MyRating />

      <section className="rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 overflow-hidden">
        <h2 className="px-5 py-3.5 font-bold text-sm text-slate-900 dark:text-white border-b border-slate-200 dark:border-slate-800 flex items-center gap-2">
          <Award className="w-4 h-4 text-amber-500" /> Yetakchilar
        </h2>
        {!rows ? (
          <p className="p-5 text-sm text-slate-500">Yuklanmoqda...</p>
        ) : rows.length === 0 ? (
          <p className="p-5 text-sm text-slate-500">Hali hech kim ball to'plamagan. Birinchi bo'ling — masala yeching.</p>
        ) : (
          <table className="w-full text-sm">
            <thead className="text-xs text-slate-500 bg-slate-50 dark:bg-slate-800/50">
              <tr>
                <th className="text-left px-5 py-2.5 w-14">#</th>
                <th className="text-left px-5 py-2.5">Foydalanuvchi</th>
                <th className="text-left px-5 py-2.5 hidden sm:table-cell">Platformalar</th>
                <th className="text-right px-5 py-2.5">Ballar</th>
                <th className="text-right px-5 py-2.5">Reyting</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
              {rows.map((r) => (
                <tr key={r.username}>
                  <td className="px-5 py-3 font-mono text-slate-500">{r.rank}</td>
                  <td className="px-5 py-3 font-semibold text-slate-900 dark:text-white">{r.username}</td>
                  <td className="px-5 py-3 hidden sm:table-cell text-xs text-slate-500">
                    {r.parts.map((p) => `${platformName(p.platform)} ${p.rating}`).join(" · ")}
                  </td>
                  <td className="px-5 py-3 text-right text-slate-600 dark:text-slate-300">{r.points}</td>
                  <td className="px-5 py-3 text-right font-bold text-blue-600">{r.combined ?? "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </div>
  );
}
