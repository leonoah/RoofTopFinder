import { weekday } from "./search.ts";
export const DAYS = ["ראשון", "שני", "שלישי", "רביעי", "חמישי", "שישי", "שבת"];
const MONTHS = ["ינואר", "פברואר", "מרץ", "אפריל", "מאי", "יוני", "יולי", "אוגוסט", "ספטמבר", "אוקטובר", "נובמבר", "דצמבר"];
export const dayName = (iso: string) => (weekday(iso) === 6 ? "שבת" : `יום ${DAYS[weekday(iso)]}`);
export const longDate = (iso: string) => `${dayName(iso)}, ${+iso.slice(8)} ב${MONTHS[+iso.slice(5, 7) - 1]}`;
export const shortDate = (iso: string) => `${+iso.slice(8)}.${+iso.slice(5, 7)}`;
export const localToday = () => { const d = new Date(); return new Date(d.getTime() - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); };
