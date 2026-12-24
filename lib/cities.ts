import type { City } from "./types.ts";

export const CITIES: City[] = [
  { id: "los-angeles", he: "לוס אנג׳לס", en: "Los Angeles", aliases: ["לוס אנגלס", "la", "אל איי", "hollywood", "הוליווד"] },
  { id: "miami", he: "מיאמי", en: "Miami", aliases: ["miami beach", "מיאמי ביץ"] },
  { id: "new-york", he: "ניו יורק", en: "New York", aliases: ["nyc", "ny", "new york city", "ניו-יורק", "manhattan", "מנהטן", "brooklyn", "ברוקלין"] },
  { id: "london", he: "לונדון", en: "London", aliases: [] },
  { id: "paris", he: "פריז", en: "Paris", aliases: ["פריס"] },
  { id: "barcelona", he: "ברצלונה", en: "Barcelona", aliases: ["bcn"] },
  { id: "berlin", he: "ברלין", en: "Berlin", aliases: [] },
  { id: "istanbul", he: "איסטנבול", en: "Istanbul", aliases: ["אסטנבול", "אינסטנבול"] },
  { id: "tel-aviv", he: "תל אביב", en: "Tel Aviv", aliases: ["תל אביב יפו", "ת״א", "תא", "tlv", "tel aviv yafo", "יפו"] },
  { id: "dubai", he: "דובאי", en: "Dubai", aliases: ["דובי"] },
  { id: "bangkok", he: "בנגקוק", en: "Bangkok", aliases: ["בנקוק", "bkk"] },
  { id: "singapore", he: "סינגפור", en: "Singapore", aliases: ["sg"] },
];

export const normalize = (s: string) =>
  s.toLowerCase().normalize("NFKD").replace(/[\u0300-\u036f]/g, "").replace(/['"׳״’`.,]/g, "").replace(/[-–־_]/g, " ").replace(/\s+/g, " ").trim();

const names = (c: City) => [c.he, c.en, c.id, ...c.aliases].map(normalize);

export function findCity(q: string): City | undefined {
  const n = normalize(q);
  return n ? CITIES.find((c) => names(c).includes(n)) : undefined;
}
export function suggest(q: string): City[] {
  const n = normalize(q);
  return n ? CITIES.filter((c) => names(c).some((x) => x.startsWith(n) || x.includes(" " + n))) : CITIES;
}
