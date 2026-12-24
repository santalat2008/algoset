"use client";

import { Suspense, useState } from "react";
import { useSearchParams } from "next/navigation";
import Link from "next/link";
import { CheckCircle2, Loader2, Lock } from "lucide-react";
import { api } from "@/lib/api";

const INPUT =
  "w-full px-3 py-2.5 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-xl text-sm text-slate-900 dark:text-white outline-none focus:border-blue-500";

function ResetPasswordContent() {
  const params = useSearchParams();
  const uid = params.get("uid") || "";
  const token = params.get("token") || "";

  const [password, setPassword] = useState("");
  const [repeat, setRepeat] = useState("");
  const [show, setShow] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [username, setUsername] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    if (password !== repeat) {
      setError("Ikkala parol bir xil emas.");
      return;
    }
    setLoading(true);
    try {
      const res = await api.confirmPasswordReset(uid, token, password);
      setUsername(res.username);
    } catch (err) {
      setError(err.message || "Xatolik yuz berdi. Qayta urinib ko'ring.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-[70vh] flex items-center justify-center px-4 py-12">
      <div className="w-full max-w-md bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-3xl p-8 shadow-xl">
        <div className="w-14 h-14 rounded-2xl bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400 mx-auto mb-4 flex items-center justify-center">
          {username ? <CheckCircle2 className="w-7 h-7" /> : <Lock className="w-7 h-7" />}
        </div>
        <h1 className="text-xl font-bold text-center text-slate-900 dark:text-white">
          {username ? "Parol yangilandi" : "Yangi parol o'rnatish"}
        </h1>

        {username ? (
          <p role="status" className="mt-3 text-sm text-center text-slate-700 dark:text-slate-300">
            Endi yuqoridagi <b>Kirish</b> tugmasini bosing. Foydalanuvchi nomingiz: <b>{username}</b>
          </p>
        ) : !uid || !token ? (
          <p role="alert" className="mt-3 text-sm text-center text-rose-600 dark:text-rose-400">
            Havola to'liq emas. Xatdagi havolani to'liq oching yoki yangisini so'rang.
          </p>
        ) : (
          <form onSubmit={handleSubmit} className="mt-4 space-y-3">
            {error && <p role="alert" className="text-xs text-rose-600 dark:text-rose-400 text-center">{error}</p>}
            <input
              type={show ? "text" : "password"}
              required
              minLength={6}
              autoComplete="new-password"
              aria-label="Yangi parol"
              placeholder="Yangi parol (kamida 6 ta belgi)"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className={INPUT}
            />
            <input
              type={show ? "text" : "password"}
              required
              minLength={6}
              autoComplete="new-password"
              aria-label="Yangi parolni takrorlang"
              placeholder="Parolni takrorlang"
              value={repeat}
              onChange={(e) => setRepeat(e.target.value)}
              className={INPUT}
            />
            <label className="flex items-center gap-2 text-xs text-slate-600 dark:text-slate-400">
              <input type="checkbox" checked={show} onChange={(e) => setShow(e.target.checked)} />
              Parolni ko'rsatish
            </label>
            <button
              type="submit"
              disabled={loading}
              className="w-full py-3 rounded-xl bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white text-sm font-semibold flex items-center justify-center gap-2"
            >
              {loading && <Loader2 className="w-4 h-4 animate-spin" />}
              Saqlash
            </button>
          </form>
        )}

        {!username && (
          <p className="mt-5 text-center">
            <Link href="/forgot-password" className="text-xs text-blue-600 dark:text-blue-400 hover:underline">Yangi havola so'rash</Link>
          </p>
        )}
      </div>
    </div>
  );
}

export default function ResetPasswordPage() {
  return (
    <Suspense fallback={<div className="min-h-[70vh] flex items-center justify-center"><Loader2 className="w-8 h-8 animate-spin text-blue-600" /></div>}>
      <ResetPasswordContent />
    </Suspense>
  );
}
