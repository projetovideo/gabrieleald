// Função da Vercel: busca fotos de arquivo (b-roll) no Wikimedia Commons, só com licença livre
// (domínio público, CC0 ou CC BY, com crédito). O navegador carrega a miniatura direto do Wikimedia (CORS aberto).
// GET /api/broll?q=termo+em+inglês  (&tipo=recorte: só PNG, para objetos sem fundo)
const CACHE = new Map();
const UA = "EstudioGuiado/1.0 (ferramenta de video; https://commons.wikimedia.org)";

function licencaOk(l) {
  l = String(l || "").toLowerCase();
  if (/(^|[\s-])(sa|nc|nd)\b|share|fair use/.test(l)) return false;
  return /public domain|^pd|cc0|no restrictions|^cc by( \d|$)|^cc-by( |-\d|$)/.test(l);
}
function texto(html) { return String(html || "").replace(/<[^>]*>/g, " ").replace(/\s+/g, " ").trim().slice(0, 120); }

async function buscar(q, png) {
  const u = "https://commons.wikimedia.org/w/api.php?" + new URLSearchParams({
    action: "query", format: "json", generator: "search", gsrsearch: q + (png ? " filemime:image/png" : " filetype:bitmap"), gsrnamespace: "6", gsrlimit: "14",
    prop: "imageinfo", iiprop: "url|extmetadata|size", iiurlwidth: "960", iiextmetadatafilter: "LicenseShortName|Artist|ObjectName",
  });
  const r = await fetch(u, { headers: { "user-agent": UA } });
  if (!r.ok) return [];
  const j = await r.json();
  const pags = Object.values((j.query && j.query.pages) || {}).sort((a, b) => (a.index || 0) - (b.index || 0));
  return pags.map((p) => {
    const i = (p.imageinfo || [])[0] || {}, m = i.extmetadata || {};
    const lic = m.LicenseShortName && m.LicenseShortName.value;
    if (!i.thumburl || !licencaOk(lic) || (i.width || 0) < 300) return null;
    return {
      url: i.thumburl, w: i.thumbwidth, h: i.thumbheight,
      titulo: texto(m.ObjectName && m.ObjectName.value) || p.title.replace(/^File:|\.\w+$/g, ""),
      autor: texto(m.Artist && m.Artist.value) || "autor desconhecido", licenca: lic, pagina: i.descriptionurl,
    };
  }).filter(Boolean).slice(0, 6);
}

module.exports = async function handler(req, res) {
  const q = String((req.query && req.query.q) || "").replace(/\s+/g, " ").trim().slice(0, 100);
  if (q.length < 2) return res.status(400).json({ erro: "Informe o termo da busca." });
  try {
    const png = req.query && req.query.tipo === "recorte", k = (png ? "png:" : "") + q;
    if (!CACHE.has(k)) CACHE.set(k, await buscar(q, png));
    res.setHeader("cache-control", "public, max-age=86400");
    return res.status(200).json({ fotos: CACHE.get(k) });
  } catch (e) {
    return res.status(502).json({ erro: "Não foi possível buscar imagens agora.", fotos: [] });
  }
};
