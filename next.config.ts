import { hostname, networkInterfaces } from "node:os";
import type { NextConfig } from "next";

// `next dev` only trusts localhost by default. Allow this computer's own network addresses too,
// so the site also works when it is opened from a phone or through the "Network" URL.
const lan = Object.values(networkInterfaces()).flatMap((list) => list ?? []).filter((i) => i.family === "IPv4" && !i.internal).map((i) => i.address);

const config: NextConfig = { allowedDevOrigins: [...lan, hostname().toLowerCase()] };
export default config;
