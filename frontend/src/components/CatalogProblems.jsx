"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { CheckCircle2, ExternalLink, Search, Shuffle } from "lucide-react";
import { api, AUTH_EVENT } from "@/lib/api";
import { LEVELS } from "@/lib/levels.mjs";

const NAMES = { codeforces: "Codeforces", robocontest: "Robocontest" };
// Codeforces rates problems from 800 to 3500 in steps of 100.
const RATINGS = Array.from({ length: 28 }, (_, i) => 800 + i * 100);
const SELECT = "px-3.5 py-2.5 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-sm font-semibold";

export default function CatalogProblems({ platform, query = "" }) {
  const [search, setSearch] = useState(query);
  const [term, setTerm] = useState(query);
  const [level, setLevel] = useState("");
  const [minRating, setMinRating] = useState("");
  const [maxRating, setMaxRating] = useState("");
  const [page, setPage] = useState(1);
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const [version, setVersion] = useState(0); // bumped when the login changes (solved marks)

  useEffect(() => {
    setSearch(query);
  }, [query]);

  useEffect(() => {
    const t = setTimeout(() => {
      if (search.trim() !== term) {
        setTerm(search.trim());
        setPage(1);
      }
    }, 300);
    return () => clearTimeout(t);
  }, [search, term]);

  useEffect(() => {
    const bump = () => setVersion((v) => v + 1);
    window.addEventListener(AUTH_EVENT, bump);
    return () => window.removeEventListener(AUTH_EVENT, bump);
  }, []);

  useEffect(() => {
    let current = true;
    setError("");
    api.getCatalog({ platform, level, min_rating: minRating, max_rating: maxRating, q: term, page })
      .then((d) => current && setData(d))
      .catch((e) => current && setError(e.message || "Yuklab bo'lmadi."));
    return () => {
      current = false;
    };
  }, [platform, level, minRating, maxRating, term, page, version]);

  // Choosing a "from" above the "to" (or the reverse) moves the other end along.
  function chooseRating(end, value) {
    if (end === "min") {
      setMinRating(value);
      if (value && maxRating && Number(value) > Number(maxRating)) setMaxRating(value);
    } else {
      setMaxRating(value);
      if (value && minRating && Number(value) < Number(minRating)) setMinRating(value);
    }
    setPage(1);
  }

  async function openRandom() {
    // Opened before the request so the browser does not treat it as a pop-up.
    const tab = window.open("", "_blank");
    if (tab) tab.opener = null;
    try {
      const pick = await api.getCatalog({ platform, level, min_rating: minRating, max_rating: maxRating, q: term, random: 1 });
      if (pick && tab) tab.location = pick.url;
      else tab?.close();
    } catch {
      tab?.close();
    }
  }

  const pages = data ? Math.max(1, Math.ceil(data.count / 30)) : 1;

  return (
    <div className="space-y-4">
      <p className="text-sm text-slate-600 dark:text-slate-400">
        Masala {NAMES[platform]} saytida ochiladi va o'sha yerda yechiladi. Yechganlaringiz bu yerda belgilanishi uchun{" "}
        <Link href="/profile#accounts" className="font-bold text-blue-600">akkauntingizni bog'lang</Link>.
        Ro'yxat har kuni yangilanadi.
      </p>

      <div className="flex flex-wrap gap-2">
        <div className="relative flex-1 min-w-[14rem]">
          <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
          <input
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Nomi, raqami yoki mavzusi..."
            aria-label="Qidirish"
            className="w-full pl-9 pr-4 py-2.5 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/30"
          />
        </div>
        {platform === "codeforces" ? (
          <>
            <select value={minRating} onChange={(e) => chooseRating("min", e.target.value)} aria-label="Reyting (dan)" className={SELECT}>
              <option value="">Reyting: dan</option>
              {RATINGS.map((r) => <option key={r} value={r}>{r} dan</option>)}
            </select>
            <select value={maxRating} onChange={(e) => chooseRating("max", e.target.value)} aria-label="Reyting (gacha)" className={SELECT}>
              <option value="">Reyting: gacha</option>
              {RATINGS.map((r) => <option key={r} value={r}>{r} gacha</option>)}
            </select>
          </>
        ) : (
        <select
          value={level}
          onChange={(e) => {
            setLevel(e.target.value);
            setPage(1);
          }}
          aria-label="Daraja"
          className="px-3.5 py-2.5 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-sm font-semibold"
        >
          <option value="">Barcha darajalar</option>
          {Object.entries(LEVELS).map(([id, l]) => (
            <option key={id} value={id}>{l.label}</option>
          ))}
        </select>
        )}
        <button onClick={openRandom} className="inline-flex items-center gap-2 px-4 py-2.5 rounded-2xl bg-amber-400 hover:bg-amber-300 text-slate-900 text-sm font-bold">
          <Shuffle className="w-4 h-4" /> Tasodifiy masala
        </button>
      </div>

      {error && <p className="text-sm text-rose-600">{error}</p>}
      {!data && !error && <p className="text-sm text-slate-500">Yuklanmoqda...</p>}

      {data && (
        <>
          <p className="text-xs text-slate-500">{data.count} ta masala</p>
          <ul className="rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 divide-y divide-slate-100 dark:divide-slate-800 overflow-hidden">
            {data.results.map((p) => (
              <li key={p.external_id}>
                <a href={p.url} target="_blank" rel="noopener noreferrer" className="flex items-center gap-3 px-4 sm:px-5 py-3.5 hover:bg-slate-50 dark:hover:bg-slate-800/50">
                  {p.solved ? (
                    <CheckCircle2 className="w-5 h-5 text-emerald-500 shrink-0" aria-label="Yechilgan" />
                  ) : (
                    <span className="w-5 h-5 rounded-full border-2 border-slate-200 dark:border-slate-700 shrink-0" />
                  )}
                  <span className="w-16 shrink-0 font-mono text-xs text-slate-500">{p.external_id}</span>
                  <span className="flex-1 min-w-0">
                    <span className="block text-sm font-bold text-slate-900 dark:text-white truncate">{p.title}</span>
                    <span className="block text-[11px] text-slate-500 truncate">{(p.tags || []).join(" · ")}</span>
                  </span>
                  {p.level && (
                    <span className={`px-2.5 py-1 rounded-full text-[11px] font-bold shrink-0 ${LEVELS[p.level].tone}`}>
                      {p.rating || LEVELS[p.level].label}
                    </span>
                  )}
                  <ExternalLink className="w-4 h-4 text-slate-400 shrink-0" />
                </a>
              </li>
            ))}
            {data.results.length === 0 && <li className="p-10 text-center text-sm text-slate-500">Mos masala topilmadi.</li>}
          </ul>
          <div className="flex items-center justify-center gap-3 text-sm font-bold">
            <button disabled={page <= 1} onClick={() => setPage(page - 1)} className="px-4 py-2 rounded-xl border border-slate-200 dark:border-slate-700 disabled:opacity-40">Oldingi</button>
            <span className="text-slate-500">{page} / {pages}</span>
            <button disabled={page >= pages} onClick={() => setPage(page + 1)} className="px-4 py-2 rounded-xl border border-slate-200 dark:border-slate-700 disabled:opacity-40">Keyingi</button>
          </div>
        </>
      )}
    </div>
  );
}
