import type { Metadata, Viewport } from "next";
import "@fontsource/karantina/hebrew-700.css";
import "@fontsource/karantina/latin-700.css";
import "@fontsource/ibm-plex-sans-hebrew/hebrew-400.css";
import "@fontsource/ibm-plex-sans-hebrew/latin-400.css";
import "@fontsource/ibm-plex-sans-hebrew/hebrew-600.css";
import "@fontsource/ibm-plex-sans-hebrew/latin-600.css";
import "./globals.css";

export const metadata: Metadata = {
  title: "עד הגג | מסיבות רופטופ לפי עיר ותאריך",
  description: "בוחרים עיר ותאריך ומקבלים את מסיבות הרופטופ: שעות, מחירים וקישור לכרטיסים.",
};
export const viewport: Viewport = { themeColor: "#071a22" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return <html lang="he" dir="rtl"><body>{children}</body></html>;
}
