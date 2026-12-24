"use client";

import { useEffect } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { api } from "@/lib/api";

// A random id kept in this browser lets the server count each visitor once. No personal data.
function visitorId() {
  let id = localStorage.getItem("algoset_visitor");
  if (!id) {
    const bytes = crypto.getRandomValues(new Uint8Array(16));
    id = Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
    localStorage.setItem("algoset_visitor", id);
  }
  return id;
}

export default function Footer() {
  const pathname = usePathname();

  useEffect(() => {
    try {
      const today = new Date().toDateString();
      if (localStorage.getItem("algoset_visit_day") === today) return;
      api.recordVisit(visitorId())
        .then(() => localStorage.setItem("algoset_visit_day", today))
        .catch(() => {});
    } catch {
      // Storage blocked: this visit is simply not counted.
    }
  }, []);

  // The code editor fills the whole screen.
  if (/^\/problems\/.+/.test(pathname)) return null;

  return (
    <footer className="mt-12 border-t border-slate-200 dark:border-slate-800">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs text-slate-500">
        <p>AlgoSet — o'zbek tilida dasturlash va algoritmlar.</p>
        <nav className="flex gap-4 font-semibold">
          <Link href="/learn">O'rganish</Link>
          <Link href="/problems">Masalalar</Link>
          <Link href="/contests">Musobaqalar</Link>
          <Link href="/ratings">Reyting</Link>
        </nav>
      </div>
    </footer>
  );
}
