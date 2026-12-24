import "./globals.css";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";

export const metadata = {
  title: "AlgoSet - Algoritmlar va Dasturlash Platformasi",
  description: "Interaktiv darslar, amaliy masalalar va real dasturlash musobaqalari platformasi.",
};

export default function RootLayout({ children }) {
  return (
    <html lang="uz">
      <body className="min-h-screen bg-[#f9f6f0] dark:bg-[#0a1118] text-slate-900 dark:text-slate-100 antialiased flex flex-col transition-colors">
        <Navbar />
        <main className="flex-1">{children}</main>
        <Footer />
      </body>
    </html>
  );
}
