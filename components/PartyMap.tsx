"use client";
import { useEffect, useRef, useState } from "react";
import { createRoot, type Root } from "react-dom/client";
import type { Map as MlMap } from "maplibre-gl";
import type { Party } from "@/lib/types";
import Cover from "./Cover";
import { when } from "./PartyCard";

const STYLE = "https://tiles.openfreemap.org/styles/dark";
type Spot = { lat: number; lon: number; on: boolean; items: Party[] };

function spots(onDate: Party[], venues: Party[]): Spot[] {
  const by = new Map<string, Spot>();
  for (const [list, on] of [[onDate, true], [venues, false]] as const) for (const p of list) {
    if (p.lat === null || p.lon === null) continue;
    const key = `${p.lat.toFixed(4)},${p.lon.toFixed(4)}`, s = by.get(key);
    if (s) { s.items.push(p); s.on ||= on; } else by.set(key, { lat: p.lat, lon: p.lon, on, items: [p] });
  }
  return [...by.values()];
}

function Popup({ items }: { items: Party[] }) {
  return <div className="pop">{items.map((p) => {
    const t = when(p);
    return <article key={p.id}>
      <div className="ph"><Cover p={p} eager /></div>
      <div className="tx">
        <a href={p.url} target="_blank" rel="noopener noreferrer"><bdi>{p.title}</bdi></a>
        <p><bdi>{[p.venue, p.area].filter(Boolean).join(", ")}</bdi></p>
        <p>{p.floor && <>קומה {p.floor}. </>}{t}{t && p.price && ", "}{p.price && <bdi>{p.price}</bdi>}</p>
        {p.approx && <p>המיקום במפה משוער.</p>}
      </div>
    </article>;
  })}</div>;
}

export default function PartyMap({ onDate, venues }: { onDate: Party[]; venues: Party[] }) {
  const box = useRef<HTMLDivElement>(null); const [error, setError] = useState(false);
  const list = spots(onDate, venues), missing = [...onDate, ...venues].filter((p) => p.lat === null).length;
  const key = list.map((s) => s.items.map((p) => p.id).join("+")).join("|");

  useEffect(() => {
    if (!box.current || !list.length) return;
    let map: MlMap | undefined, dead = false; const roots: Root[] = [];
    (async () => {
      const ml = await import("maplibre-gl");
      if (dead || !box.current) return;
      ml.setWorkerUrl("/maplibre-gl-worker.mjs");
      const bounds = new ml.LngLatBounds(); list.forEach((s) => bounds.extend([s.lon, s.lat]));
      map = new ml.Map({
        container: box.current, style: STYLE, bounds, fitBoundsOptions: { padding: { top: 70, bottom: 50, left: 50, right: 50 }, maxZoom: 14 }, cooperativeGestures: true,
        locale: { "CooperativeGesturesHandler.WindowsHelpText": "כדי להגדיל את המפה, החזיקו Ctrl וגללו", "CooperativeGesturesHandler.MacHelpText": "כדי להגדיל את המפה, החזיקו ⌘ וגללו", "CooperativeGesturesHandler.MobileHelpText": "הזיזו את המפה עם שתי אצבעות", "NavigationControl.ZoomIn": "הגדלה", "NavigationControl.ZoomOut": "הקטנה", "Popup.Close": "סגירה", "Marker.Title": "מסיבה במפה" },
      });
      map.addControl(new ml.NavigationControl({ showCompass: false }), "top-left");
      map.on("error", (e) => { if (!map?.isStyleLoaded() && /style|fetch|load/i.test(String(e.error?.message))) setError(true); });
      map.on("style.load", () => { setError(false); for (const l of map!.getStyle().layers) if (l.type === "symbol" && l.layout?.["text-field"] && !/shield|housenumber/.test(l.id)) map!.setLayoutProperty(l.id, "text-field", ["coalesce", ["get", "name:en"], ["get", "name:latin"], ["get", "name"]]); });
      for (const s of [...list].sort((a, b) => +a.on - +b.on)) {
        const el = document.createElement("div"); el.className = "pin" + (s.on ? "" : " venue") + (s.items.length > 1 ? " many" : "");
        const b = document.createElement("b"); b.textContent = s.items.length > 1 ? `×${s.items.length}` : s.items[0].floor ? String(s.items[0].floor) : "♪"; el.append(b);
        const node = document.createElement("div"), root = createRoot(node); roots.push(root); root.render(<Popup items={s.items} />);
        const popup = new ml.Popup({ maxWidth: "290px", offset: 20 }).setDOMContent(node);
        new ml.Marker({ element: el }).setLngLat([s.lon, s.lat]).setPopup(popup).addTo(map);
        el.setAttribute("role", "button"); el.setAttribute("aria-label", s.items.map((p) => p.title).join(", ")); el.tabIndex = 0;
      }
    })().catch(() => setError(true));
    return () => { dead = true; map?.remove(); setTimeout(() => roots.forEach((r) => r.unmount())); };
  }, [key]); // eslint-disable-line

  return <>
    <div className="map" ref={box} role="region" aria-label="מפת המסיבות" />
    {error && <p className="notice">רקע המפה לא נטען. בדקו את החיבור לאינטרנט, או חזרו לתצוגת הרשימה.</p>}
    <p className="map-legend"><span><i />מסיבה בתאריך הזה</span>{venues.length > 0 && <span><i className="v" />גג שכדאי לבדוק</span>}<span>המספר בסיכה הוא הקומה</span></p>
    {missing > 0 && <p className="map-note">{missing === 1 ? "מסיבה אחת" : `${missing} מסיבות`} בלי מיקום ידוע מופיעות רק ברשימה.</p>}
  </>;
}
