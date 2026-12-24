import Link from "next/link";

export default function NotFound() {
  return (
    <div className="max-w-md mx-auto px-4 py-24 text-center space-y-4">
      <p className="text-5xl font-extrabold text-blue-600">404</p>
      <h1 className="text-xl font-bold text-slate-900 dark:text-white">Sahifa topilmadi</h1>
      <p className="text-sm text-slate-500">Havola eskirgan yoki noto'g'ri yozilgan bo'lishi mumkin.</p>
      <div className="flex justify-center gap-3 pt-2">
        <Link href="/" className="px-4 py-2.5 rounded-xl bg-blue-600 text-white text-sm font-bold">Bosh sahifa</Link>
        <Link href="/problems" className="px-4 py-2.5 rounded-xl border border-slate-200 dark:border-slate-700 text-sm font-bold text-slate-700 dark:text-slate-200">Masalalar</Link>
      </div>
    </div>
  );
}
