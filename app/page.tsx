import raw from "@/data/parties.json";
import Home from "@/components/Home";
import type { Party } from "@/lib/types";

const ALL = raw as Party[];
/** The party whose picture represents each city on the landing page. */
const LEAD: Record<string, string> = { "tel-aviv": "tlv-haiku", bangkok: "bkk-tichuca", "new-york": "nyc-230-nye", london: "ldn-madison", dubai: "dxb-aura", miami: "mia-rosa", barcelona: "bcn-roof-nye", berlin: "ber-klunker", paris: "par-perchoir", singapore: "sin-elevate", istanbul: "ist-360", "los-angeles": "lax-harriet-nye" };
export default function Page() {
  const perCity: Record<string, { total: number; nye: number; lead: Party }> = {};
  for (const p of ALL) {
    const c = (perCity[p.city] ??= { total: 0, nye: 0, lead: ALL.find((x) => x.id === LEAD[p.city]) ?? p });
    c.total++; if (p.date === "2026-12-31") c.nye++;
  }
  return <Home perCity={perCity} />;
}
