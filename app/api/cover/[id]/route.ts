import { NextResponse } from "next/server";
import raw from "@/data/parties.json";
import { findImage } from "@/lib/cover";
import type { Party } from "@/lib/types";

const ALL = raw as Party[];
const DAY = 86400;
const cache = new Map<string, { at: number; image: string | null }>();
const running = new Map<string, Promise<string | null>>();

async function lookUp(page: string): Promise<string | null> {
  try {
    const res = await fetch(page, {
      headers: { "user-agent": "Mozilla/5.0 (compatible; RoofTopFinder/1.0; link preview)", accept: "text/html" },
      signal: AbortSignal.timeout(8000), cache: "no-store",
    });
    if (!res.ok || !res.body) return null;
    // Preview tags sit in <head>, so stop reading once it ends.
    const reader = res.body.getReader(), dec = new TextDecoder(); let html = "";
    while (html.length < 600_000 && !/<\/head>/i.test(html.slice(-70_000))) {
      const { done, value } = await reader.read(); if (done) break; html += dec.decode(value, { stream: true });
    }
    reader.cancel().catch(() => {});
    return findImage(html, res.url || page);
  } catch { return null; }
}

/** Sends the browser to the picture on the party's own page. Only pages from the catalogue are ever requested. */
export async function GET(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const page = ALL.find((p) => p.id === id)?.cover;
  if (!page) return new NextResponse(null, { status: 404 });
  let hit = cache.get(page);
  if (!hit || Date.now() - hit.at > (hit.image ? DAY : 600) * 1000) {
    let job = running.get(page);
    if (!job) { job = lookUp(page).finally(() => running.delete(page)); running.set(page, job); }
    hit = { at: Date.now(), image: await job }; cache.set(page, hit);
  }
  if (!hit.image) return new NextResponse(null, { status: 404, headers: { "cache-control": "public, max-age=600" } });
  return NextResponse.redirect(hit.image, { status: 302, headers: { "cache-control": `public, max-age=${DAY}` } });
}
