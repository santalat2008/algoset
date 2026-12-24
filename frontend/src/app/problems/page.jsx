"use client";

import { Suspense } from "react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import OwnProblems from "@/components/OwnProblems";
import CatalogProblems from "@/components/CatalogProblems";

const SOURCES = [
  { id: "algoset", label: "AlgoSet", note: "Shu yerda yechiladi" },
  { id: "codeforces", label: "Codeforces", note: "Jahon arxivi" },
  { id: "robocontest", label: "Robocontest", note: "O'zbek tilida" },
];

function Problems() {
  const params = useSearchParams();
  const source = SOURCES.some((s) => s.id === params.get("source")) ? params.get("source") : "algoset";
  const query = params.get("q") || "";

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-6">
      <h1 className="text-3xl font-extrabold tracking-tight text-slate-900 dark:text-white">Masalalar</h1>
      <nav className="grid grid-cols-3 gap-2 max-w-xl" aria-label="Masalalar manbasi">
        {SOURCES.map((s) => (
          <Link
            key={s.id}
            href={s.id === "algoset" ? "/problems" : `/problems?source=${s.id}`}
            aria-current={source === s.id ? "page" : undefined}
            className={`rounded-2xl border px-3 py-2.5 transition-colors ${
              source === s.id
                ? "bg-blue-600 border-blue-600 text-white shadow-md shadow-blue-500/20"
                : "bg-white dark:bg-slate-900 border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:border-blue-400"
            }`}
          >
            <span className="block text-sm font-bold">{s.label}</span>
            <span className={`block text-[11px] ${source === s.id ? "text-white/80" : "text-slate-500"}`}>{s.note}</span>
          </Link>
        ))}
      </nav>
      {source === "algoset" ? <OwnProblems query={query} /> : <CatalogProblems key={source} platform={source} query={query} />}
    </div>
  );
}

export default function ProblemsPage() {
  return (
    <Suspense fallback={<p className="p-10 text-sm text-slate-500">Yuklanmoqda...</p>}>
      <Problems />
    </Suspense>
  );
}
