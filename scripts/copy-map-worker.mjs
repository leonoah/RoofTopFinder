// The map library runs its parsing in a web worker, which has to be served as plain files.
import { copyFileSync } from "node:fs";
for (const f of ["maplibre-gl-worker.mjs", "maplibre-gl-shared.mjs"]) copyFileSync(new URL(`../node_modules/maplibre-gl/dist/${f}`, import.meta.url), new URL(`../public/${f}`, import.meta.url));
