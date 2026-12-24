export type Kind = "event" | "weekly" | "venue" | "live";
export interface Party {
  id: string; city: string; title: string; venue: string; area: string;
  floor: number | null; kind: Kind;
  date: string | null; days: number[] | null; months: number[] | null; until: string | null;
  start: string | null; end: string | null; price: string | null;
  genre: string; note: string; url: string; source: string; art: string; checked: string;
  /** Page whose preview picture is shown. null = no page of its own, use the illustration. */
  cover: string | null; image?: string | null;
  lat: number | null; lon: number | null; approx: boolean;
}
export interface City { id: string; he: string; en: string; aliases: string[] }
export interface SearchResult {
  query: string; city: { id: string | null; he: string; en: string }; date: string;
  onDate: Party[]; venues: Party[]; week: { date: string; count: number }[];
  live: "off" | "ok" | "error"; holiday: boolean;
}
