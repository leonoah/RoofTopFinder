"use client";
import { useEffect, useState } from "react";

/** Two doors close, the floor display climbs, the doors open on the results. */
export default function Elevator({ phase, top, label }: { phase: "closed" | "open" | null; top: number; label: string }) {
  const [n, setN] = useState(0);
  useEffect(() => {
    if (phase !== "closed") { if (phase === null) setN(0); else setN(top); return; }
    let raf = 0; const t0 = performance.now();
    const tick = (t: number) => { const k = Math.min(1, Math.max(0, (t - t0 - 180) / 720)); setN(Math.round(top * (1 - Math.pow(1 - k, 3)))); if (k < 1) raf = requestAnimationFrame(tick); };
    raf = requestAnimationFrame(tick); return () => cancelAnimationFrame(raf);
  }, [phase, top]);
  if (!phase) return null;
  return (
    <div className={"lift " + phase} aria-hidden="true">
      <i /><i />
      <div className="panel"><span>{label}</span><b>{n}</b></div>
    </div>
  );
}
