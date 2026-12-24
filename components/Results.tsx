"use client";
import dynamic from "next/dynamic";
import { useState } from "react";
import { byHeight, byTime } from "@/lib/search";
import { DAYS, longDate, shortDate } from "@/lib/format";
import { weekday } from "@/lib/search";
import type { SearchResult } from "@/lib/types";
import PartyCard from "./PartyCard";

const PartyMap = dynamic(() => import("./PartyMap"), { ssr: false, loading: () => <div className="map" aria-busy="true" /> });

const g = (q: string) => `https://www.google.com/search?q=${encodeURIComponent(q)}`;

export default function Results({ data, today, onDate }: { data: SearchResult; today: string; onDate: (d: string) => void }) {
  const [sort, setSort] = useState<"time" | "height">("time");
  const [view, setView] = useState<"list" | "map">("list");
  const { city, date, onDate: on, venues } = data;
  const list = [...on].sort(sort === "time" ? byTime : byHeight);
  const q = `rooftop party ${city.en} ${date}`;
  return (
    <section className="results" aria-labelledby="res-h">
      <header className="res-head">
        <h2 id="res-h" tabIndex={-1}><bdi>{city.he}</bdi></h2>
        <p>{longDate(date)}. {on.length === 0 ? "לא מצאנו מסיבה בתאריך הזה." : on.length === 1 ? "מסיבה אחת." : `${on.length} מסיבות.`}</p>
      </header>

      {data.week.length > 0 && (
        <div className="strip" role="group" aria-label="תאריכים סמוכים">
          {data.week.filter((d) => d.date >= today).map((d) => (
            <button key={d.date} type="button" aria-pressed={d.date === date} onClick={() => onDate(d.date)}>
              <span>{DAYS[weekday(d.date)]}</span><b><bdi>{shortDate(d.date)}</bdi></b><small>{d.count === 0 ? "אין" : d.count === 1 ? "מסיבה" : `${d.count} מסיבות`}</small>
            </button>
          ))}
        </div>
      )}
      {data.holiday && on.some((p) => p.kind === "weekly") && <p className="notice">בתאריכי חג ליינים קבועים משתנים לפעמים. כדאי לוודא בקישור לפני שיוצאים.</p>}
      {data.live === "error" && <p className="notice">החיפוש החי ב-Ticketmaster לא ענה, אז מוצגות רק המסיבות מהקטלוג. אפשר לנסות שוב בעוד רגע.</p>}

      {on.length + venues.length > 0 && (
        <div className="views" role="group" aria-label="תצוגה">
          <button type="button" aria-pressed={view === "list"} onClick={() => setView("list")}>רשימה</button>
          <button type="button" aria-pressed={view === "map"} onClick={() => setView("map")}>מפה</button>
        </div>
      )}
      {view === "map" && on.length + venues.length > 0 && <PartyMap onDate={on} venues={venues} />}

      {view === "list" && list.length > 1 && (
        <div className="sort" role="group" aria-label="מיון">
          <button type="button" aria-pressed={sort === "time"} onClick={() => setSort("time")}>לפי שעה</button>
          <button type="button" aria-pressed={sort === "height"} onClick={() => setSort("height")}>מהקומה הגבוהה</button>
        </div>
      )}
      {view === "list" && list.length > 0 && <ul className="grid" key={sort + date + city.he}>{list.map((p, i) => <PartyCard key={p.id} p={p} i={i} />)}</ul>}

      {view === "list" && venues.length > 0 && (<>
        <h3 className="sub">גגות שכדאי לבדוק</h3>
        <p className="sub-p">מקומות עם מסיבות קבועות, בלי אירוע מאומת לתאריך הזה.</p>
        <ul className="grid" key={"v" + date + city.he}>{venues.map((p, i) => <PartyCard key={p.id} p={p} i={i} />)}</ul>
      </>)}

      <div className="more">
        <h3 className="sub">{city.id ? "עוד מסיבות באותו לילה" : <>אין לנו עדיין קטלוג ל-<bdi>{city.he}</bdi></>}</h3>
        <p className="sub-p">{city.id ? "חיפושים מוכנים לעיר ולתאריך שבחרת:" : "אלה חיפושים מוכנים לעיר ולתאריך שבחרת:"}</p>
        <ul>
          <li><a href={g(q)} target="_blank" rel="noopener noreferrer">Google</a></li>
          <li><a href={g(`site:ra.co/events rooftop ${city.en} ${date}`)} target="_blank" rel="noopener noreferrer">Resident Advisor</a></li>
          <li><a href={g(`site:eventbrite.com rooftop party ${city.en} ${date}`)} target="_blank" rel="noopener noreferrer">Eventbrite</a></li>
          <li><a href={g(`site:instagram.com rooftop party ${city.en}`)} target="_blank" rel="noopener noreferrer">Instagram</a></li>
        </ul>
      </div>
    </section>
  );
}
