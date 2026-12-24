/** Finds the picture a page offers for link previews (og:image, then twitter:image). Returns an absolute https URL. */
export function findImage(html: string, pageUrl: string): string | null {
  const found: Record<string, string> = {};
  for (const [tag] of html.matchAll(/<meta\b[^>]*>/gi)) {
    const key = tag.match(/\b(?:property|name)\s*=\s*["']?([\w:.-]+)/i)?.[1]?.toLowerCase();
    const value = tag.match(/\bcontent\s*=\s*(?:"([^"]*)"|'([^']*)')/i);
    if (key && value) found[key] ??= (value[1] ?? value[2] ?? "").trim();
  }
  for (const key of ["og:image:secure_url", "og:image", "og:image:url", "twitter:image", "twitter:image:src"]) {
    if (!found[key]) continue;
    try {
      const u = new URL(found[key].replace(/&amp;/g, "&").replace(/&#x2F;/gi, "/"), pageUrl);
      if (u.protocol === "http:") u.protocol = "https:";
      if (u.protocol === "https:") return u.href;
    } catch { /* try the next tag */ }
  }
  return null;
}
