"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { Search, ChevronRight, CheckCircle2, Circle, Filter, Code2, Lock, BookOpen, RotateCw } from "lucide-react";
import { api, AUTH_EVENT } from "@/lib/api";
import { acceptanceLabel, matchesFilters, problemHref, sectionCounts, tagCounts } from "@/lib/problemCatalog.mjs";

const PAGE = 50;

const DIFF_LABEL = { Easy: "Oson", Medium: "O'rtacha", Hard: "Qiyin" };
const DIFF_TONE = {
  Oson: "bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400",
  "O'rtacha": "bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400",
  Qiyin: "bg-rose-50 dark:bg-rose-950/60 text-rose-600 dark:text-rose-400",
};

const selectClass =
  "px-3.5 py-2.5 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl text-xs sm:text-sm text-slate-700 dark:text-slate-300 font-semibold focus:outline-none focus:ring-2 focus:ring-blue-500/20 shadow-sm";

function StatusIcon({ problem }) {
  if (problem.user_status === "solved") return <CheckCircle2 className="w-5 h-5 text-emerald-500" aria-label="Yechilgan" />;
  if (problem.course?.locked) return <Lock className="w-5 h-5 text-slate-300 dark:text-slate-600" aria-label="Yopiq" />;
  if (problem.user_status === "attempted")
    return (
      <div className="w-5 h-5 rounded-full border-2 border-amber-500 flex items-center justify-center" aria-label="Urinilgan">
        <div className="w-2 h-2 rounded-full bg-amber-500" />
      </div>
    );
  return <Circle className="w-5 h-5 text-slate-300 dark:text-slate-600" aria-label="Yechilmagan" />;
}

export default function OwnProblems({ query = "" }) {
  const [problems, setProblems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [filters, setFilters] = useState({ search: "", difficulty: "all", section: "all", kind: "all", status: "all", tag: "all" });
  const [shown, setShown] = useState(PAGE);

  // The navbar search opens /problems?q=...
  useEffect(() => {
    setFilters((f) => ({ ...f, search: query }));
    setShown(PAGE);
  }, [query]);

  const load = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      setProblems(await api.getProblemCatalog());
    } catch (err) {
      setError(err?.message || "Masalalarni yuklab bo'lmadi.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
    // Signing in or out changes solved marks and locks.
    window.addEventListener(AUTH_EVENT, load);
    return () => window.removeEventListener(AUTH_EVENT, load);
  }, [load]);

  const setFilter = (key, value) => {
    setFilters((f) => ({ ...f, [key]: value }));
    setShown(PAGE);
  };

  const sections = useMemo(() => sectionCounts(problems), [problems]);
  const tags = useMemo(() => tagCounts(problems), [problems]);
  const filtered = useMemo(() => problems.filter((p) => matchesFilters(p, filters)), [problems, filters]);
  const solvedTotal = problems.filter((p) => p.user_status === "solved").length;

  const sectionButton = (key, title, count, solved) => {
    const active = filters.section === key;
    return (
      <button
        key={key}
        onClick={() => setFilter("section", key)}
        className={`w-full flex items-center justify-between gap-2 px-3.5 py-2.5 rounded-2xl text-xs sm:text-sm font-bold transition-all ${
          active ? "bg-blue-600 text-white shadow-md shadow-blue-500/20" : "text-slate-600 dark:text-slate-400 hover:bg-slate-50 dark:hover:bg-slate-800"
        }`}
      >
        <span className="text-left leading-snug">{title}</span>
        <span className={`text-xs px-2 py-0.5 rounded-full font-mono ${active ? "bg-white/20 text-white" : "bg-slate-100 dark:bg-slate-800 text-slate-500"}`}>
          {solved > 0 ? `${solved}/${count}` : count}
        </span>
      </button>
    );
  };

  return (
    <div>
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        <aside className="lg:col-span-3 space-y-3 bg-white dark:bg-slate-900 rounded-3xl p-5 border border-slate-200/80 dark:border-slate-800 shadow-sm h-fit">
          <div className="flex items-center gap-2 text-xs font-bold text-slate-400 uppercase tracking-wider px-2">
            <Filter className="w-3.5 h-3.5 text-blue-600" />
            Bo'limlar
          </div>
          {sectionButton("all", "Barcha masalalar", problems.length, solvedTotal)}
          <div className="border-t border-slate-100 dark:border-slate-800 pt-2 space-y-1">
            {sections.map((s) => sectionButton(s.key, s.title, s.count, s.solved))}
          </div>

          {tags.length > 0 && (
            <>
              <div className="flex items-center gap-2 text-xs font-bold text-slate-400 uppercase tracking-wider px-2 pt-3">Teglar</div>
              <div className="space-y-1">
                {tags.map((t) => (
                  <button
                    key={t.name}
                    onClick={() => setFilter("tag", filters.tag === t.name ? "all" : t.name)}
                    className={`w-full flex items-center justify-between px-3.5 py-2 rounded-xl text-xs sm:text-sm font-medium transition-all ${
                      filters.tag === t.name
                        ? "bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400 font-bold"
                        : "text-slate-600 dark:text-slate-400 hover:bg-slate-50 dark:hover:bg-slate-800"
                    }`}
                  >
                    <span className="truncate">{t.name}</span>
                    <span className="text-xs font-mono text-slate-400">{t.count}</span>
                  </button>
                ))}
              </div>
            </>
          )}
        </aside>

        <div className="order-first lg:order-none lg:col-span-9 space-y-4">
          <div className="flex flex-col xl:flex-row gap-3 xl:items-center justify-between">
            <div className="relative w-full xl:max-w-sm">
              <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
              <input
                type="text"
                value={filters.search}
                onChange={(e) => setFilter("search", e.target.value)}
                placeholder="Masala yoki dars nomi bo'yicha qidirish..."
                aria-label="Qidirish"
                className="w-full pl-9 pr-4 py-2.5 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl text-xs sm:text-sm text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500/20 focus:border-blue-500 transition-all shadow-sm"
              />
            </div>
            <div className="flex flex-wrap items-center gap-2">
              <select aria-label="Daraja" value={filters.difficulty} onChange={(e) => setFilter("difficulty", e.target.value)} className={selectClass}>
                <option value="all">Barcha darajalar</option>
                <option value="easy">Oson</option>
                <option value="medium">O'rtacha</option>
                <option value="hard">Qiyin</option>
              </select>
              <select aria-label="Turi" value={filters.kind} onChange={(e) => setFilter("kind", e.target.value)} className={selectClass}>
                <option value="all">Barcha turlar</option>
                <option value="required">Dars masalalari</option>
                <option value="bonus">Bonus masalalar</option>
                <option value="standalone">Mustaqil</option>
              </select>
              <select aria-label="Holati" value={filters.status} onChange={(e) => setFilter("status", e.target.value)} className={selectClass}>
                <option value="all">Hammasi</option>
                <option value="unsolved">Yechilmagan</option>
                <option value="solved">Yechilgan</option>
              </select>
            </div>
          </div>

          {!loading && !error && (
            <p className="text-xs text-slate-500 dark:text-slate-400 px-1">
              {filtered.length} ta masala topildi. Yopiq (<Lock className="inline w-3 h-3 -mt-0.5" />) masalalar o'z darsi ochilganda yechiladi — bosing va darsga o'ting.
            </p>
          )}

          <div className="bg-white dark:bg-slate-900 rounded-3xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
            {loading ? (
              <div className="divide-y divide-slate-100 dark:divide-slate-800" aria-busy="true">
                {Array.from({ length: 8 }).map((_, i) => (
                  <div key={i} className="px-6 py-5 flex items-center gap-4 animate-pulse">
                    <div className="w-5 h-5 rounded-full bg-slate-100 dark:bg-slate-800" />
                    <div className="h-3 rounded bg-slate-100 dark:bg-slate-800 w-1/2" />
                  </div>
                ))}
              </div>
            ) : error ? (
              <div className="p-12 text-center">
                <p className="text-sm font-semibold text-slate-700 dark:text-slate-300">Masalalarni yuklab bo'lmadi</p>
                <p className="text-xs text-slate-400 mt-1">{error}</p>
                <button onClick={load} className="mt-4 inline-flex items-center gap-2 px-4 py-2 rounded-xl border border-slate-200 dark:border-slate-700 text-sm font-bold">
                  <RotateCw className="w-4 h-4" /> Qayta urinish
                </button>
              </div>
            ) : (
              <div className="divide-y divide-slate-100 dark:divide-slate-800">
                {filtered.slice(0, shown).map((prob) => {
                  const diffLabel = DIFF_LABEL[prob.difficulty] || prob.difficulty;
                  const c = prob.course;
                  return (
                    <Link
                      key={prob.slug}
                      href={problemHref(prob)}
                      title={c?.locked ? "Bu masala darsi hali yopiq — darsga o'tish" : undefined}
                      className="flex items-center justify-between px-5 sm:px-6 py-4 hover:bg-slate-50/80 dark:hover:bg-slate-800/50 transition-colors group"
                    >
                      <div className="flex items-center gap-4 min-w-0">
                        <div className="shrink-0">
                          <StatusIcon problem={prob} />
                        </div>
                        <div className="space-y-1 min-w-0">
                          <div className="flex items-center gap-2 flex-wrap">
                            <span className={`text-sm font-bold group-hover:text-blue-600 dark:group-hover:text-blue-400 transition-colors ${c?.locked ? "text-slate-500 dark:text-slate-400" : "text-slate-900 dark:text-white"}`}>
                              {prob.title_uz || prob.title_en}
                            </span>
                            {c && !c.is_required && (
                              <span className="px-2 py-0.5 rounded-md bg-violet-50 dark:bg-violet-950/60 text-violet-600 dark:text-violet-400 text-[10px] font-bold">Bonus</span>
                            )}
                          </div>
                          <div className="flex flex-wrap items-center gap-1.5 text-[11px] text-slate-500 dark:text-slate-400">
                            {c && (
                              <span className="inline-flex items-center gap-1 truncate max-w-full">
                                <BookOpen className="w-3 h-3 shrink-0" />
                                {c.module_title} · {c.lesson_title}
                              </span>
                            )}
                            {(prob.tags || []).map((tag) => (
                              <span key={tag} className="px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-400 text-[10px] font-medium">
                                {tag}
                              </span>
                            ))}
                          </div>
                        </div>
                      </div>
                      <div className="flex items-center gap-4 sm:gap-6 shrink-0 pl-3">
                        <span className="hidden sm:block text-xs text-slate-400 font-mono">{acceptanceLabel(prob)}</span>
                        <span className={`px-2.5 py-1 rounded-full text-[11px] font-bold ${DIFF_TONE[diffLabel] || DIFF_TONE.Qiyin}`}>{diffLabel}</span>
                        <ChevronRight className="w-4 h-4 text-slate-300 dark:text-slate-600 group-hover:text-blue-600 dark:group-hover:text-blue-400 group-hover:translate-x-0.5 transition-all" />
                      </div>
                    </Link>
                  );
                })}

                {filtered.length === 0 && (
                  <div className="p-12 text-center text-slate-400">
                    <Code2 className="w-8 h-8 text-slate-300 dark:text-slate-600 mx-auto mb-2" />
                    <p className="text-sm font-semibold text-slate-700 dark:text-slate-300">Mos keluvchi masalalar topilmadi</p>
                    <p className="text-xs text-slate-400 mt-1">Filtrlarni o'zgartirib qayta urinib ko'ring.</p>
                  </div>
                )}

                {filtered.length > shown && (
                  <div className="p-4 text-center">
                    <button
                      onClick={() => setShown((n) => n + PAGE)}
                      className="px-4 py-2 rounded-xl border border-slate-200 dark:border-slate-700 text-sm font-bold text-slate-700 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800"
                    >
                      Yana ko'rsatish ({filtered.length - shown} ta qoldi)
                    </button>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
