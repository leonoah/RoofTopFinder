import type { Party } from "./types.ts";

const BASE = process.env.TICKETMASTER_BASE_URL ?? "https://app.ticketmaster.com";
const SAFE = /^https?:\/\//;

/** Live rooftop events from the Ticketmaster Discovery API. Runs on the server only, so the key never reaches the browser. */
export async function liveParties(cityEn: string, date: string): Promise<{ status: "off" | "ok" | "error"; items: Party[] }> {
  const key = process.env.TICKETMASTER_API_KEY;
  if (!key) return { status: "off", items: [] };
  const q = new URLSearchParams({ apikey: key, keyword: "rooftop", city: cityEn, localStartDateTime: `${date}T00:00:00,${date}T23:59:59`, size: "20", sort: "date,asc" });
  try {
    const res = await fetch(`${BASE}/discovery/v2/events.json?${q}`, { signal: AbortSignal.timeout(5000), next: { revalidate: 1800 } });
    if (!res.ok) return { status: "error", items: [] };
    const json = await res.json();
    const items = (json._embedded?.events ?? []).filter((e: any) => SAFE.test(e.url ?? "")).map((e: any, i: number): Party => {
      const v = e._embedded?.venues?.[0], pr = e.priceRanges?.[0];
      return {
        id: `tm-${e.id}`, city: "", title: String(e.name), venue: v?.name ?? "", area: v?.address?.line1 ?? "", floor: null, kind: "live", date,
        days: null, months: null, until: null, start: e.dates?.start?.localTime?.slice(0, 5) ?? null, end: null,
        price: pr?.min ? `מ-${pr.min} ${pr.currency}` : null, genre: e.classifications?.[0]?.genre?.name ?? "", note: "",
        url: e.url, source: e.url, art: `live-${i % 6}`, checked: "", cover: null,
        image: (e.images ?? []).filter((m: any) => m.ratio === "16_9" && /^https:/.test(m.url)).sort((a: any, b: any) => Math.abs(a.width - 1024) - Math.abs(b.width - 1024))[0]?.url ?? null,
        lat: Number(v?.location?.latitude) || null, lon: Number(v?.location?.longitude) || null, approx: false,
      };
    });
    return { status: "ok", items };
  } catch { return { status: "error", items: [] }; }
}
