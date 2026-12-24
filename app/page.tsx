import raw from "@/data/parties.json";
import Home from "@/components/Home";
import type { Party } from "@/lib/types";

const ALL = raw as Party[];
export default function Page() {
  const perCity: Record<string, { total: number; nye: number; art: string }> = {};
  for (const p of ALL) {
    const c = (perCity[p.city] ??= { total: 0, nye: 0, art: p.id });
    c.total++; if (p.date === "2026-12-31") c.nye++;
  }
  return <Home perCity={perCity} />;
}
