"use client";

import { useState } from "react";
import Link from "next/link";
import { KeyRound, Loader2, MailCheck } from "lucide-react";
import { api } from "@/lib/api";

export default function ForgotPasswordPage() {
  const [email, setEmail] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [sentMessage, setSentMessage] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      const res = await api.requestPasswordReset(email.trim());
      setSentMessage(res.detail);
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
          {sentMessage ? <MailCheck className="w-7 h-7" /> : <KeyRound className="w-7 h-7" />}
        </div>
        <h1 className="text-xl font-bold text-center text-slate-900 dark:text-white">Parolni tiklash</h1>

        {sentMessage ? (
          <div className="mt-3 space-y-3 text-center">
            <p role="status" className="text-sm text-slate-700 dark:text-slate-300">{sentMessage}</p>
            <p className="text-xs text-slate-500 dark:text-slate-400">
              Xat bir necha daqiqada keladi. Ko'rinmasa, "Spam" papkasini ham tekshiring.
            </p>
            <button type="button" onClick={() => setSentMessage("")} className="text-xs font-semibold text-blue-600 dark:text-blue-400 hover:underline">
              Boshqa email bilan urinish
            </button>
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="mt-3 space-y-4">
            <p className="text-sm text-center text-slate-500 dark:text-slate-400">
              Ro'yxatdan o'tgan emailingizni yozing, yangi parol o'rnatish havolasini yuboramiz.
            </p>
            {error && <p role="alert" className="text-xs text-rose-600 dark:text-rose-400 text-center">{error}</p>}
            <input
              type="email"
              required
              autoComplete="email"
              aria-label="Elektron pochta"
              placeholder="name@example.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-3 py-2.5 bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-xl text-sm text-slate-900 dark:text-white outline-none focus:border-blue-500"
            />
            <button
              type="submit"
              disabled={loading}
              className="w-full py-3 rounded-xl bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white text-sm font-semibold flex items-center justify-center gap-2"
            >
              {loading && <Loader2 className="w-4 h-4 animate-spin" />}
              Havola yuborish
            </button>
          </form>
        )}

        <p className="mt-5 text-center">
          <Link href="/" className="text-xs text-slate-500 dark:text-slate-400 hover:underline">Bosh sahifaga qaytish</Link>
        </p>
      </div>
    </div>
  );
}
