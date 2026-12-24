import type { Party } from "./types.ts";

/** All date maths runs on plain YYYY-MM-DD strings in UTC, so the visitor's time zone never shifts a party by a day. */
const utc = (iso: string) => new Date(iso + "T00:00:00Z");
export const addDays = (iso: string, n: number) => new Date(utc(iso).getTime() + n * 864e5).toISOString().slice(0, 10);
export const weekday = (iso: string) => utc(iso).getUTCDay();
export const isDate = (s: string) => /^\d{4}-\d{2}-\d{2}$/.test(s) && !Number.isNaN(+utc(s)) && utc(s).toISOString().slice(0, 10) === s;
export const isHoliday = (iso: string) => ["12-24", "12-25", "12-31", "01-01"].includes(iso.slice(5));

const inSeason = (p: Party, iso: string) => !p.months || p.months.includes(Number(iso.slice(5, 7)));

export function partiesOn(all: Party[], city: string, iso: string) {
  const mine = all.filter((p) => p.city === city);
  const events = mine.filter((p) => p.kind === "event" && p.date === iso);
  const taken = new Set(events.map((p) => p.venue));
  const weekly = mine.filter((p) => p.kind === "weekly" && !taken.has(p.venue) && inSeason(p, iso) && (!p.until || iso <= p.until) && p.days!.includes(weekday(iso)));
  const onDate = [...events, ...weekly].sort(byTime);
  onDate.forEach((p) => taken.add(p.venue));
  const venues = mine.filter((p) => p.kind === "venue" && !taken.has(p.venue) && inSeason(p, iso)).sort(byHeight);
  return { onDate, venues };
}
export const byTime = (a: Party, b: Party) => (a.start ?? "99").localeCompare(b.start ?? "99");
export const byHeight = (a: Party, b: Party) => (b.floor ?? -1) - (a.floor ?? -1);
