"use client";
import { useCallback, useEffect, useRef, useState } from "react";
import { CITIES, findCity } from "@/lib/cities";
import { addDays, isDate, weekday } from "@/lib/search";
import { localToday } from "@/lib/format";
import type { SearchResult } from "@/lib/types";
import CityInput from "./CityInput";
import Elevator from "./Elevator";
import Results from "./Results";
import Skyline from "./Skyline";

const wait = (ms: number) => new Promise((r) => setTimeout(r, ms));

export default function Home({ perCity }: { perCity: Record<string, { total: number; nye: number; art: string }> }) {
  const [city, setCity] = useState(""); const [date, setDate] = useState(""); const [today, setToday] = useState("");
  const [data, setData] = useState<SearchResult | null>(null); const [error, setError] = useState(""); const [noCity, setNoCity] = useState(false);
  const [busy, setBusy] = useState(false); const [lift, setLift] = useState<"closed" | "open" | null>(null); const [top, setTop] = useState(20);
  const run = useRef(0); const out = useRef<HTMLDivElement>(null);

  const search = useCallback(async (c: string, d: string, o: { ride?: boolean; push?: boolean } = {}) => {
    const { ride = true, push = true } = o; const me = ++run.current;
    if (!c.trim()) { setNoCity(true); return; }
    setNoCity(false); setError(""); setBusy(true);
    const known = findCity(c); if (known) setCity(known.he);
    const animate = ride && !matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (animate) { setTop(20); setLift("closed"); } else setLift(null);
    try {
      const [res] = await Promise.all([fetch(`/api/parties?${new URLSearchParams({ city: c, date: d })}`), animate ? wait(260) : null]);
      const json = await res.json(); if (!res.ok) throw new Error(json.error);
      if (me !== run.current) return;
      const r = json as SearchResult; const floors = [...r.onDate, ...r.venues].map((p) => p.floor ?? 0);
      setTop(Math.max(12, ...floors)); setData(r);
      if (push) history.pushState(null, "", `?${new URLSearchParams({ city: known?.en ?? c.trim(), date: d })}`);
      if (animate) await wait(720);
      if (me !== run.current) return;
      if (ride) requestAnimationFrame(() => { out.current?.scrollIntoView({ behavior: "instant", block: "start" }); out.current?.querySelector<HTMLElement>("h2")?.focus({ preventScroll: true }); });
      if (animate) { setLift("open"); setTimeout(() => { if (me === run.current) setLift(null); }, 560); }
    } catch (e) {
      if (me !== run.current) return;
      setLift(null); setError(e instanceof Error && /[א-ת]/.test(e.message) ? e.message : "החיפוש לא הצליח. בדקו את החיבור ונסו שוב.");
    } finally { if (me === run.current) setBusy(false); }
  }, []);

  useEffect(() => {
    const load = () => {
      const u = new URLSearchParams(location.search), t = localToday(), c = u.get("city") ?? "", d = u.get("date") ?? "";
      const day = isDate(d) ? d : t; setToday(t); setDate(day);
      if (c) { setCity(findCity(c)?.he ?? c); search(c, day, { ride: false, push: false }); } else { run.current++; setLift(null); setBusy(false); setData(null); }
    };
    load(); addEventListener("popstate", load); return () => removeEventListener("popstate", load);
  }, [search]);

  const pickCity = useCallback((id: string) => { setCity(CITIES.find((c) => c.id === id)!.he); setNoCity(false); }, []);
  const go = (id: string, d = date) => { const c = CITIES.find((x) => x.id === id)!; setCity(c.he); setDate(d); search(c.en, d); };
  const active = findCity(city)?.id ?? null;
  const friday = today ? addDays(today, (5 - weekday(today) + 7) % 7) : "";
  const year = today ? (today.slice(5) === "01-01" ? today.slice(0, 4) : today.slice(0, 4)) : "";
  const quick = today ? [["הערב", today], ["שישי הקרוב", friday], ["סילבסטר", `${year}-12-31`]].filter(([, d], i, a) => a.findIndex((x) => x[1] === d) === i) : [];
  const nye = CITIES.filter((c) => perCity[c.id]?.nye), showNye = today !== "" && today <= "2026-12-31";

  return (
    <>
      <Elevator phase={lift} top={top} label={findCity(city)?.he ?? city} />
      <div className="hero">
        <div className="sun" /><div className="beam b1" /><div className="beam b2" />
        <header className="bar"><a href="/" className="logo"><i />עד הגג</a></header>
        <main className="lead">
          <h1>הלילה עולים לגג</h1>
          <p>בוחרים עיר ותאריך ומקבלים את מסיבות הרופטופ, עם שעות, מחירים וקישור לכרטיסים.</p>
          <form className="search" onSubmit={(e) => { e.preventDefault(); search(city, date); }}>
            <CityInput value={city} onChange={(v) => { setCity(v); setNoCity(false); }} invalid={noCity} />
            <div className="field"><label htmlFor="date">תאריך</label><input id="date" type="date" required value={date} min={today || undefined} onChange={(e) => setDate(e.target.value)} /></div>
            <button type="submit" disabled={busy || !date}>{busy ? "עולים…" : "עולים לגג"}</button>
          </form>
          <div className="quick">
            {quick.map(([l, d]) => <button key={l} type="button" aria-pressed={d === date} onClick={() => setDate(d)}>{l}</button>)}
          </div>
          <p className="err" id="city-err" role="alert">{noCity ? "איפה חוגגים? כתבו שם של עיר." : error}</p>
        </main>
        <Skyline active={active} onPick={pickCity} />
      </div>

      <div ref={out} className="out" aria-busy={busy}>
        {data && <Results data={data} today={today} onDate={(d) => { setDate(d); search(data.city.en, d, { ride: false }); }} />}
        {!data && !busy && (
          <section className="cities" aria-labelledby="c-h">
            {showNye && (
              <div className="nye">
                <h2>סילבסטר על הגג</h2>
                <p>{nye.reduce((s, c) => s + perCity[c.id].nye, 0)} מסיבות ב-31.12, ב-{nye.length} ערים.</p>
                <div>{nye.map((c) => <button key={c.id} type="button" onClick={() => go(c.id, "2026-12-31")}>{c.he} <b>{perCity[c.id].nye}</b></button>)}</div>
              </div>
            )}
            <h2 id="c-h">לאיזו עיר עולים?</h2>
            <ul>
              {CITIES.map((c) => (
                <li key={c.id}><button type="button" onClick={() => go(c.id)}>
                  <img src={`/art/${perCity[c.id].art}.webp`} alt="" width={720} height={900} loading="lazy" />
                  <span><b>{c.he}</b><small>{perCity[c.id].total} מסיבות וגגות</small></span>
                </button></li>
              ))}
            </ul>
          </section>
        )}
      </div>
      <footer>
        <p>הפרטים נבדקו מול מקורות ציבוריים ב-24 בדצמבר 2026. שעות, מחירים וזמינות משתנים, אז כדאי לוודא בקישור לפני שיוצאים.</p>
        <p>התמונות הן איורים מקוריים ולא צילומים של המקומות.</p>
      </footer>
    </>
  );
}
