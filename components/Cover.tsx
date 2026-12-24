"use client";
import { useEffect, useRef, useState } from "react";
import type { Party } from "@/lib/types";

export const artOf = (p: Party) => `/art/${p.kind === "live" ? p.art : p.id}.webp`;
export const photoOf = (p: Party) => p.image ?? (p.cover ? `/api/cover/${p.id}` : null);

/** The picture from the party's own page. Falls back to our illustration when there is none, or it is only a small logo. */
export default function Cover({ p, eager }: { p: Party; eager?: boolean }) {
  const photo = photoOf(p); const [failed, setFailed] = useState(!photo); const [ready, setReady] = useState(false);
  const ref = useRef<HTMLImageElement>(null);
  const check = (el: HTMLImageElement) => (el.naturalWidth < 240 || el.naturalHeight < 160 ? setFailed(true) : setReady(true));
  // The picture can finish (or fail) before React attaches its handlers.
  useEffect(() => { const el = ref.current; if (el?.complete && !failed) { if (el.naturalWidth) check(el); else if (eager) setFailed(true); } }, []); // eslint-disable-line
  if (failed) return <img className="art" src={artOf(p)} alt="" width={720} height={900} loading="lazy" decoding="async" />;
  return <img ref={ref} className={"cover" + (ready ? " ready" : "")} src={photo!} alt="" width={1200} height={900} loading={eager ? "eager" : "lazy"} decoding="async" referrerPolicy="no-referrer"
    onLoad={(e) => check(e.currentTarget)} onError={() => setFailed(true)} />;
}
