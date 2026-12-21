"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { ArrowRight, Cpu, Lock, Terminal, CheckCircle2 } from "lucide-react";
import { api } from "@/lib/api";

const ICONS = { terminal: Terminal, cpu: Cpu };

export default function LearnPage() {
  const [tracks, setTracks] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api.getTracks().then(setTracks).catch((e) => setError(e.message || "Yuklab bo'lmadi."));
  }, []);

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8">
      <header className="space-y-2">
        <h1 className="text-3xl font-extrabold text-slate-900 dark:text-white tracking-tight">O'rganish yo'nalishlari</h1>
        <p className="text-slate-600 dark:text-slate-400 max-w-2xl">
          Darslar ketma-ket ochiladi: darsni o'qing va uning majburiy masalalarini yeching — keyingi dars avtomatik ochiladi.
          Bonus masalalar qo'shimcha ball beradi.
        </p>
      </header>

      {error && <p className="text-rose-600 text-sm">{error}</p>}
      {!tracks && !error && <p className="text-slate-500 text-sm">Yuklanmoqda...</p>}

      <div className="grid md:grid-cols-2 gap-6">
        {(tracks || []).map((t) => {
          const Icon = ICONS[t.icon] || Terminal;
          const percent = t.lesson_count ? Math.round((t.completed_count / t.lesson_count) * 100) : 0;
          return (
            <Link
              key={t.slug}
              href={`/learn/${t.slug}`}
              className="group relative p-6 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 hover:border-blue-400 dark:hover:border-blue-700 shadow-sm transition-all space-y-4"
            >
              <div className="flex items-start justify-between">
                <div className="w-12 h-12 rounded-2xl bg-blue-600 text-white flex items-center justify-center shadow-md shadow-blue-500/20">
                  <Icon className="w-6 h-6" />
                </div>
                {!t.is_unlocked ? (
                  <span className="inline-flex items-center gap-1 text-xs font-bold text-slate-500 bg-slate-100 dark:bg-slate-800 px-2.5 py-1 rounded-full">
                    <Lock className="w-3.5 h-3.5" /> Yopiq
                  </span>
                ) : percent === 100 ? (
                  <span className="inline-flex items-center gap-1 text-xs font-bold text-emerald-600 bg-emerald-50 dark:bg-emerald-950/50 px-2.5 py-1 rounded-full">
                    <CheckCircle2 className="w-3.5 h-3.5" /> Tugallangan
                  </span>
                ) : null}
              </div>
              <div>
                <h2 className="text-xl font-bold text-slate-900 dark:text-white">{t.title}</h2>
                <p className="text-sm text-slate-600 dark:text-slate-400 mt-1">{t.description}</p>
                {!t.is_unlocked && t.requires_track && (
                  <p className="text-xs text-slate-500 mt-2">Avval Python yo'nalishini to'liq tugating.</p>
                )}
              </div>
              <div className="space-y-1.5">
                <div className="flex justify-between text-xs font-semibold text-slate-500">
                  <span>{t.completed_count}/{t.lesson_count} dars</span>
                  <span>{percent}%</span>
                </div>
                <div className="h-2 rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                  <div className="h-full bg-blue-600 rounded-full transition-all" style={{ width: `${percent}%` }} />
                </div>
              </div>
              <span className="inline-flex items-center gap-1.5 text-sm font-bold text-blue-600 group-hover:gap-2.5 transition-all">
                Kurs xaritasi <ArrowRight className="w-4 h-4" />
              </span>
            </Link>
          );
        })}
      </div>
    </div>
  );
}
