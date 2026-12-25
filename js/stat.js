// Descarga de JSON normal o comprimido.
const b64 = (s) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; };
/** JSON normal o comprimido con gzip dentro de {z} */
export async function getJSON(url) { const r = await fetch(url); if (!r.ok) throw new Error('No se pudo cargar ' + url); const j = await r.json(); if (!j.z) return j; return new Response(new Blob([b64(j.z)]).stream().pipeThrough(new DecompressionStream('gzip'))).json(); }
