"use client";
import { memo, useEffect, useRef, useState } from "react";
import marks from "@/data/landmarks.json";
import { CITIES } from "@/lib/cities";

type Mark = { w: number; h: number; d: string; tip: [number, number] };
const M = marks as unknown as Record<string, Mark>;
const GAP = 46, H = 430;
let cur = 40;
const placed = CITIES.map((c) => { const x = cur; cur += M[c.id].w + GAP; return { ...c, x, m: M[c.id] }; });
const TOTAL = cur;

// Deterministic filler blocks behind and in front of the landmarks (same on server and client).
const rnd = (i: number) => { const v = Math.sin(i * 127.1) * 43758.5453; return v - Math.floor(v); };
function blocks(seed: number, lo: number, hi: number, wLo: number, wHi: number) {
  const out: [number, number, number][] = []; let x = -20, i = seed;
  while (x < TOTAL) { const w = Math.round(wLo + rnd(i) * (wHi - wLo)); out.push([Math.round(x), w, Math.round(lo + rnd(i + 0.5) * (hi - lo))]); x += w + 2; i++; }
  return out;
}
const BACK = blocks(3, 70, 190, 34, 78), FRONT = blocks(90, 18, 74, 40, 96);
const path = (b: [number, number, number][]) => b.map(([x, w, h]) => `M${x} 0V${-h}h${w}V0z`).join("");
const LIGHTS = FRONT.flatMap(([x, w, h], k) => Array.from({ length: Math.floor((w * h) / 420) }, (_, j) => ({ x: x + 5 + Math.floor(rnd(k * 31 + j) * ((w - 10) / 9)) * 9, y: -(8 + Math.floor(rnd(k * 17 + j + 0.3) * ((h - 12) / 10)) * 10), t: j % 9 })));

function Skyline({ active, onPick }: { active: string | null; onPick: (id: string) => void }) {
  const box = useRef<HTMLDivElement>(null);
  const [shift, setShift] = useState<number | null>(null);
  useEffect(() => {
    const el = box.current; if (!el) return;
    const place = () => {
      const scale = el.clientHeight / H, full = TOTAL * scale, view = el.clientWidth;
      const c = placed.find((p) => p.id === (active ?? "berlin"))!;
      setShift(full <= view ? (view - full) / 2 : Math.min(0, Math.max(view - full, view / 2 - (c.x + c.m.w / 2) * scale)));
    };
    place(); const ro = new ResizeObserver(place); ro.observe(el); return () => ro.disconnect();
  }, [active]);

  return (
    <div className="skyline" ref={box} dir="ltr">
      <svg viewBox={`0 ${-H} ${TOTAL} ${H}`} style={{ aspectRatio: `${TOTAL} / ${H}`, transform: `translate3d(${shift ?? 0}px,0,0)`, opacity: shift === null ? 0 : 1 }} aria-hidden="true">
        <path d={path(BACK)} className="sky-back" />
        {placed.map((p) => (
          <g key={p.id} transform={`translate(${p.x} 0)`} className={"mark" + (active === p.id ? " on" : "")} onClick={() => onPick(p.id)}>
            <rect x={-GAP / 2} y={-H} width={p.m.w + GAP} height={H} fill="transparent" />
            <path d={p.m.d} fillRule="evenodd" />
            <circle cx={p.m.tip[0]} cy={p.m.tip[1]} r="3.6" className="beacon" style={{ animationDelay: `${(p.x % 17) / -8}s` }} />
            <text x={p.m.w / 2} y={-p.m.h - 22} textAnchor="middle">{p.he}</text>
          </g>
        ))}
        <path d={path(FRONT)} className="sky-front" />
        {LIGHTS.map((l, i) => <rect key={i} x={l.x} y={l.y} width="4" height="5" className={l.t === 0 ? "win blink" : "win"} style={l.t === 0 ? { animationDelay: `${-(i % 11)}s` } : undefined} />)}
      </svg>
    </div>
  );
}
export default memo(Skyline);
