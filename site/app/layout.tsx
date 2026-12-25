import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Ranadheer Reddy // Multiverse Portfolio",
  description: "AI/ML, Full-Stack Development, Anime, Marvel, Automotive & Hacking Aesthetics",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className="bg-background text-slate-100 min-selection:bg-cyan-500 min-selection:text-black">
        {children}
      </body>
    </html>
  );
}
