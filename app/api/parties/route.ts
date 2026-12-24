import { NextResponse, type NextRequest } from "next/server";
import raw from "@/data/parties.json";
import { findCity } from "@/lib/cities";
import { liveParties } from "@/lib/live";
import { addDays, byTime, isDate, isHoliday, partiesOn } from "@/lib/search";
import type { Party, SearchResult } from "@/lib/types";

const ALL = raw as Party[];

export async function GET(req: NextRequest) {
  const query = (req.nextUrl.searchParams.get("city") ?? "").trim().slice(0, 60);
  const date = req.nextUrl.searchParams.get("date") ?? "";
  if (!query) return NextResponse.json({ error: "חסר שם של עיר" }, { status: 400 });
  if (!isDate(date)) return NextResponse.json({ error: "התאריך לא תקין" }, { status: 400 });

  const city = findCity(query);
  const { onDate, venues } = city ? partiesOn(ALL, city.id, date) : { onDate: [], venues: [] };
  const live = await liveParties(city?.en ?? query, date);
  const body: SearchResult = {
    query, date, holiday: isHoliday(date), live: live.status, venues,
    city: city ? { id: city.id, he: city.he, en: city.en } : { id: null, he: query, en: query },
    onDate: [...onDate, ...live.items].sort(byTime),
    week: city ? Array.from({ length: 10 }, (_, i) => addDays(date, i - 2)).map((d) => ({ date: d, count: partiesOn(ALL, city.id, d).onDate.length })) : [],
  };
  return NextResponse.json(body);
}
