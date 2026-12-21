"use client";

import { useCallback, useEffect, useState } from "react";
import { Bell, CheckCircle2, Link2, RefreshCw, Send, Trash2 } from "lucide-react";
import { api } from "@/lib/api";
import { platformName } from "@/lib/learn.mjs";

const PLATFORMS = [
  { id: "codeforces", hint: "Masalan: tourist" },
  { id: "leetcode", hint: "LeetCode foydalanuvchi nomi", note: "Eksperimental: LeetCode rasmiy API taqdim etmaydi." },
  { id: "robocontest", hint: "Robocontest foydalanuvchi nomi", note: "Eksperimental: Robocontest reytingi umumiy reytingga qo'shilmaydi." },
];

const LEADS = { 10: "10 daqiqa", 15: "15 daqiqa", 30: "30 daqiqa", 60: "1 soat", 120: "2 soat", 180: "3 soat", 1440: "1 kun" };

function AccountCard({ platform, account, onChange }) {
  const [handle, setHandle] = useState("");
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  async function run(fn, okMessage) {
    setBusy(true);
    setMessage("");
    try {
      const res = await fn();
      if (okMessage) setMessage(typeof okMessage === "function" ? okMessage(res) : okMessage);
      onChange();
    } catch (e) {
      setMessage(e.message);
      if (e.status === 409) onChange();
    } finally {
      setBusy(false);
    }
  }

  const verified = account?.status === "verified";
  return (
    <div className="p-4 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-3">
      <div className="flex items-center justify-between">
        <span className="font-bold text-sm text-slate-900 dark:text-white">{platformName(platform.id)}</span>
        {verified && (
          <span className="inline-flex items-center gap-1 text-xs font-bold text-emerald-600">
            <CheckCircle2 className="w-4 h-4" /> {account.handle}
          </span>
        )}
      </div>

      {platform.disabled ? (
        <p className="text-xs text-slate-500">{platform.note}</p>
      ) : verified ? (
        <>
          <div className="grid grid-cols-3 gap-2 text-center text-xs">
            <div><p className="text-slate-500">Reyting</p><p className="font-bold text-slate-900 dark:text-white">{account.rating ?? "—"}</p></div>
            <div><p className="text-slate-500">Musobaqalar</p><p className="font-bold text-slate-900 dark:text-white">{account.rated_contests}</p></div>
            <div><p className="text-slate-500">Yechilgan</p><p className="font-bold text-slate-900 dark:text-white">{account.solved_count ?? "—"}</p></div>
          </div>
          <div className="flex gap-2">
            <button disabled={busy} onClick={() => run(() => api.syncAccount(platform.id), (r) => `Yangilandi. Yangi tasdiqlangan masalalar: ${r.new_solves}`)}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-100 dark:bg-slate-800 text-xs font-bold">
              <RefreshCw className={`w-3.5 h-3.5 ${busy ? "animate-spin" : ""}`} /> Yangilash
            </button>
            <button disabled={busy} onClick={() => confirm("Akkaunt bog'lanishini o'chirasizmi?") && run(() => api.unlinkAccount(platform.id))}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-rose-600 hover:bg-rose-50 dark:hover:bg-rose-950/40 text-xs font-bold">
              <Trash2 className="w-3.5 h-3.5" /> Uzish
            </button>
          </div>
        </>
      ) : account ? (
        <>
          <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">{account.instructions}</p>
          {account.verification_token && (
            <code className="block text-xs font-mono bg-slate-100 dark:bg-slate-800 rounded-lg px-3 py-2 select-all">{account.verification_token}</code>
          )}
          <div className="flex gap-2">
            <button disabled={busy} onClick={() => run(() => api.verifyAccount(platform.id), "Akkaunt tasdiqlandi!")}
                    className="px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white text-xs font-bold">
              Tasdiqlash
            </button>
            <button disabled={busy} onClick={() => run(() => api.unlinkAccount(platform.id))}
                    className="px-3 py-1.5 rounded-xl text-slate-600 dark:text-slate-300 text-xs font-bold">
              Bekor qilish
            </button>
          </div>
        </>
      ) : (
        <form className="flex gap-2" onSubmit={(e) => { e.preventDefault(); if (handle.trim()) run(() => api.linkAccount(platform.id, handle.trim())); }}>
          <input value={handle} onChange={(e) => setHandle(e.target.value)} placeholder={platform.hint}
                 className="flex-1 min-w-0 px-3 py-1.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs" />
          <button disabled={busy || !handle.trim()} className="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white text-xs font-bold">
            <Link2 className="w-3.5 h-3.5" /> Bog'lash
          </button>
        </form>
      )}
      {platform.note && !platform.disabled && <p className="text-[11px] text-slate-400">{platform.note}</p>}
      {message && <p className="text-xs text-slate-600 dark:text-slate-400">{message}</p>}
    </div>
  );
}

function NotificationSettings() {
  const [pref, setPref] = useState(null);
  const [message, setMessage] = useState("");

  const load = useCallback(() => { api.getNotificationPrefs().then(setPref).catch(() => {}); }, []);
  useEffect(load, [load]);

  async function update(data) {
    try {
      setPref(await api.updateNotificationPrefs(data));
    } catch (e) {
      setMessage(e.message);
    }
  }

  async function connectTelegram() {
    try {
      const res = await api.linkTelegram();
      if (res.url) window.open(res.url, "_blank", "noopener");
      setMessage("Telegram'da botga \"Start\" ni bosing, so'ng bu sahifani yangilang.");
    } catch (e) {
      setMessage(e.message);
    }
  }

  if (!pref) return null;
  return (
    <div className="p-4 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-3">
      <div className="flex items-center gap-2 font-bold text-sm text-slate-900 dark:text-white">
        <Bell className="w-4 h-4 text-blue-600" /> Musobaqa eslatmalari (Telegram)
      </div>
      {!pref.telegram_available ? (
        <p className="text-xs text-slate-500">Telegram bot hali sozlanmagan.</p>
      ) : pref.telegram_linked ? (
        <div className="flex items-center justify-between gap-2">
          <span className="inline-flex items-center gap-1 text-xs font-bold text-emerald-600"><CheckCircle2 className="w-4 h-4" /> Telegram ulangan</span>
          <button onClick={async () => { await api.unlinkTelegram(); load(); }} className="text-xs font-bold text-rose-600">Uzish</button>
        </div>
      ) : (
        <button onClick={connectTelegram} className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-sky-500 hover:bg-sky-600 text-white text-xs font-bold">
          <Send className="w-3.5 h-3.5" /> Telegram'ni ulash
        </button>
      )}
      <label className="flex items-center gap-2 text-xs text-slate-700 dark:text-slate-300">
        <input type="checkbox" checked={pref.contest_reminders} onChange={(e) => update({ contest_reminders: e.target.checked })} />
        Eslatmalarni yuborish
      </label>
      <div className="flex flex-wrap items-center gap-3 text-xs text-slate-700 dark:text-slate-300">
        <span>Qachon:</span>
        <select value={pref.remind_minutes_before} onChange={(e) => update({ remind_minutes_before: Number(e.target.value) })}
                className="px-2 py-1 rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700">
          {pref.allowed_leads.map((m) => <option key={m} value={m}>{LEADS[m] || `${m} daqiqa`} oldin</option>)}
        </select>
        {pref.allowed_platforms.map((pl) => (
          <label key={pl} className="flex items-center gap-1.5">
            <input type="checkbox" checked={pref.platforms.includes(pl)}
                   onChange={(e) => update({ platforms: e.target.checked ? [...pref.platforms, pl] : pref.platforms.filter((x) => x !== pl) })} />
            {platformName(pl)}
          </label>
        ))}
      </div>
      {message && <p className="text-xs text-slate-600 dark:text-slate-400">{message}</p>}
    </div>
  );
}

export default function AccountsPanel() {
  const [accounts, setAccounts] = useState([]);
  const load = useCallback(() => { api.getLinkedAccounts().then(setAccounts).catch(() => {}); }, []);
  useEffect(load, [load]);

  return (
    <section id="accounts" className="bg-white dark:bg-slate-900 rounded-3xl p-6 sm:p-8 border border-slate-200/80 dark:border-slate-800 shadow-sm space-y-5">
      <div>
        <h3 className="text-base font-bold text-slate-900 dark:text-white">Tashqi platformalar va bildirishnomalar</h3>
        <p className="text-xs text-slate-500 mt-1">
          Algoritmlar yo'nalishidagi majburiy masalalar Codeforces'da yechiladi va bog'langan akkaunt orqali tasdiqlanadi.
          Robocontest masalalari — bonus. Codeforces va LeetCode akkauntlari umumiy reytingingizni ham hisoblaydi.
        </p>
      </div>
      <div className="grid md:grid-cols-3 gap-4">
        {PLATFORMS.map((p) => (
          <AccountCard key={p.id} platform={p} account={accounts.find((a) => a.platform === p.id)} onChange={load} />
        ))}
      </div>
      <NotificationSettings />
    </section>
  );
}
