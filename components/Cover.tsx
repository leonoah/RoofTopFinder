"use client";
import { useEffect, useState } from "react";
import type { Party } from "@/lib/types";

export const artOf = (p: Party) => `/art/${p.kind === "live" ? p.art : p.id}.webp`;
/** The version changes with the source page, so an updated catalogue never shows a picture the browser kept from before. */
const version = (s: string) => { let h = 5381; for (const c of s) h = (h * 33 + c.charCodeAt(0)) >>> 0; return h.toString(36); };
export const photoOf = (p: Party) => p.image ?? (p.cover ? `/api/cover/${p.id}?v=${version(p.cover)}` : null);

/** The picture from the party's own page. Falls back to our illustration when there is none, or it is only a small logo. */
export default function Cover({ p, eager }: { p: Party; eager?: boolean }) {
  const photo = photoOf(p); const [failed, setFailed] = useState(!photo); const [ready, setReady] = useState(false);
  // Start loading only once React is listening, so a picture that fails early is never missed.
  const [live, setLive] = useState(false); useEffect(() => setLive(true), []);
  const check = (el: HTMLImageElement) => (el.naturalWidth < 240 || el.naturalHeight < 160 ? setFailed(true) : setReady(true));
  if (failed) return <img className="art" src={artOf(p)} alt="" width={720} height={900} loading="lazy" decoding="async" />;
  if (!live) return null;
  return <img className={"cover" + (ready ? " ready" : "")} src={photo!} alt="" width={1200} height={900} loading={eager ? "eager" : "lazy"} decoding="async" referrerPolicy="no-referrer"
    onLoad={(e) => check(e.currentTarget)} onError={() => setFailed(true)} />;
}
