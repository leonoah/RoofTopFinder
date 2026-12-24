"use client";
import { useId, useState } from "react";
import { suggest } from "@/lib/cities";

export default function CityInput({ value, onChange, invalid }: { value: string; onChange: (v: string) => void; invalid: boolean }) {
  const id = useId(); const [open, setOpen] = useState(false); const [hi, setHi] = useState(-1);
  const list = suggest(value); const show = open && list.length > 0;
  const pick = (v: string) => { onChange(v); setOpen(false); setHi(-1); };
  return (
    <div className="field city">
      <label htmlFor={id}>עיר</label>
      <input id={id} value={value} placeholder="למשל בנגקוק" autoComplete="off" maxLength={60} role="combobox" aria-expanded={show} aria-controls={id + "l"}
        aria-autocomplete="list" aria-activedescendant={show && hi >= 0 ? `${id}-${hi}` : undefined} aria-invalid={invalid} aria-describedby={invalid ? "city-err" : undefined}
        onChange={(e) => { onChange(e.target.value); setOpen(true); setHi(-1); }} onFocus={() => setOpen(true)} onBlur={() => setOpen(false)}
        onKeyDown={(e) => {
          if (e.key === "ArrowDown") { e.preventDefault(); setOpen(true); setHi((hi + 1) % list.length); }
          else if (e.key === "ArrowUp") { e.preventDefault(); setHi((hi - 1 + list.length) % list.length); }
          else if (e.key === "Enter" && show && hi >= 0) { e.preventDefault(); pick(list[hi].he); }
          else if (e.key === "Escape") setOpen(false);
        }} />
      {show && (
        <ul id={id + "l"} role="listbox" aria-label="ערים">
          {list.map((c, i) => (
            <li key={c.id} id={`${id}-${i}`} role="option" aria-selected={i === hi} onPointerDown={(e) => { e.preventDefault(); pick(c.he); }}>
              <span>{c.he}</span><bdi>{c.en}</bdi>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
