"use client";

import Link from "next/link";
import { BookOpen, ExternalLink } from "lucide-react";

// The React learning studio is frozen. Lessons and problems live as Markdown/TOML in content/uz
// and are imported with `python manage.py import_content`; quick fixes go through Django Admin.
const ADMIN_URL = `${(process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api").replace(/\/api\/?$/, "")}/admin/`;

export default function LearningStudioFrozen() {
  return (
    <div className="max-w-2xl mx-auto px-4 py-16 space-y-6">
      <div className="w-14 h-14 rounded-2xl bg-emerald-600 text-white flex items-center justify-center">
        <BookOpen className="w-7 h-7" />
      </div>
      <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white">Learning Studio to'xtatilgan</h1>
      <div className="space-y-3 text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
        <p>
          Darslar va masalalar endi git'dagi <code className="font-mono">content/uz</code> papkasida (Markdown va TOML) saqlanadi
          va <code className="font-mono">python manage.py import_content</code> buyrug'i bilan yuklanadi.
        </p>
        <p>Tezkor tahrirlar, nashr qilish va foydalanuvchi progressini ko'rish uchun Django Admin'dan foydalaning.</p>
      </div>
      <div className="flex gap-3">
        <a href={ADMIN_URL} className="inline-flex items-center gap-2 px-5 py-2.5 rounded-2xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-bold">
          Django Admin <ExternalLink className="w-4 h-4" />
        </a>
        <Link href="/learn" className="inline-flex items-center px-5 py-2.5 rounded-2xl border border-slate-200 dark:border-slate-700 text-sm font-bold">
          O'rganish sahifasi
        </Link>
      </div>
    </div>
  );
}
