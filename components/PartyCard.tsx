import type { Party } from "@/lib/types";
import { DAYS } from "@/lib/format";

function when(p: Party) {
  if (!p.start) return p.kind === "venue" ? null : "השעה בקישור";
  return p.end ? <bdi dir="ltr">{p.start}–{p.end}</bdi> : <>מ-<bdi>{p.start}</bdi></>;
}
function status(p: Party) {
  if (p.kind === "event") return "אירוע בתאריך הזה";
  if (p.kind === "live") return "מ-Ticketmaster";
  if (p.kind === "weekly") return p.days!.length > 4 ? "פתוח ברוב הערבים" : `ליין קבוע: ${p.days!.map((d) => DAYS[d]).join(", ")}`;
  return "לבדוק מה קורה הערב";
}
export default function PartyCard({ p, i }: { p: Party; i: number }) {
  const art = p.kind === "live" ? p.art : p.id, t = when(p);
  return (
    <li className={"card " + p.kind} style={{ "--i": Math.min(i, 9) } as React.CSSProperties}>
      <div className="thumb">
        <img src={`/art/${art}.webp`} alt="" width={720} height={900} loading={i < 4 ? "eager" : "lazy"} decoding="async" />
        {p.floor && <p className="floor"><span>קומה</span><b>{p.floor}</b></p>}
      </div>
      <div className="body">
        <p className="status">{status(p)}</p>
        <h3><a href={p.url} target="_blank" rel="noopener noreferrer"><bdi>{p.title}</bdi><span className="sr"> (נפתח בלשונית חדשה)</span></a></h3>
        <p className="place"><bdi>{[p.venue, p.area].filter(Boolean).join(", ")}</bdi></p>
        {(t || p.price) && <p className="facts">{t && <span>{t}</span>}{p.price && <span><bdi>{p.price}</bdi></span>}</p>}
        {p.note && <p className="note">{p.note}</p>}
        <p className="foot"><span className="go">{p.kind === "venue" ? "לעמוד המקום" : "לפרטים ולכרטיסים"} <i aria-hidden="true">↖</i></span><span className="genre">{p.genre}</span></p>
        {p.source !== p.url && <p className="src"><a href={p.source} target="_blank" rel="noopener noreferrer">מקור המידע</a></p>}
      </div>
    </li>
  );
}
