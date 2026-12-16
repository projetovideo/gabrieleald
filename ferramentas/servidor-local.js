// Roda o site no computador, sem a Vercel: serve os arquivos e as funções de api/.
// Uso, na raiz do repositório:  node ferramentas/servidor-local.js   e abra http://localhost:3000
// As chaves vêm do arquivo .env.local (que não vai para o git). ROTEIRO_TESTE=1 evita gastar com o Claude.
const http = require("http"), fs = require("fs"), path = require("path");

const RAIZ = path.join(__dirname, "..");
const PORTA = Number(process.env.PORT) || 3000;
const TIPOS = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".json": "application/json", ".jpg": "image/jpeg", ".png": "image/png", ".css": "text/css", ".svg": "image/svg+xml", ".mp4": "video/mp4", ".wav": "audio/wav" };

// .env.local: uma linha NOME=valor por chave
const env = path.join(RAIZ, ".env.local");
if (fs.existsSync(env)) fs.readFileSync(env, "utf8").split(/\r?\n/).forEach((l) => {
  const m = l.match(/^\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*?)\s*$/);
  if (m && !(m[1] in process.env)) process.env[m[1]] = m[2].replace(/^["']|["']$/g, "");
});

http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost");
  // só no computador: ferramentas/amostra-design.html grava aqui a amostra de um design (designs/amostras/<id>.mp4)
  // e ferramentas/capas-cenas.html grava a capa (designs/<id>.jpg)
  const am = url.pathname.match(/^\/__(amostra|capa)\/([a-z0-9-]+)$/);
  if (am && req.method === "PUT") {
    const partes = [], arq = am[1] === "amostra" ? path.join(RAIZ, "designs", "amostras", am[2] + ".mp4") : path.join(RAIZ, "designs", am[2] + ".jpg");
    req.on("data", (c) => partes.push(c));
    req.on("end", () => { fs.mkdirSync(path.dirname(arq), { recursive: true }); fs.writeFileSync(arq, Buffer.concat(partes)); res.writeHead(200); res.end("ok"); });
    return;
  }
  if (url.pathname.startsWith("/api/")) {
    const nome = url.pathname.slice(5).replace(/\.js$/, "");
    if (!/^[a-z0-9-]+$/.test(nome) || !fs.existsSync(path.join(RAIZ, "api", nome + ".js"))) { res.writeHead(404); return res.end(); }
    let corpo = "";
    req.on("data", (c) => (corpo += c));
    req.on("end", async () => {
      // o mesmo formato de req/res que a Vercel entrega às funções
      req.query = Object.fromEntries(url.searchParams);
      try { req.body = corpo ? JSON.parse(corpo) : {}; } catch (e) { req.body = corpo; }
      res.status = (c) => { res.statusCode = c; return res; };
      res.json = (o) => { res.setHeader("content-type", "application/json"); res.end(JSON.stringify(o)); };
      try { await require(path.join(RAIZ, "api", nome + ".js"))(req, res); }
      catch (e) { console.error(e); if (!res.headersSent) res.status(500).json({ erro: "Erro no servidor local: " + e.message }); }
    });
    return;
  }
  const arq = path.normalize(path.join(RAIZ, decodeURIComponent(url.pathname === "/" ? "/index.html" : url.pathname)));
  if (!arq.startsWith(RAIZ + path.sep) || !fs.existsSync(arq) || !fs.statSync(arq).isFile()) { res.writeHead(404); return res.end("Não encontrado"); }
  res.writeHead(200, { "content-type": TIPOS[path.extname(arq)] || "application/octet-stream" });
  fs.createReadStream(arq).pipe(res);
}).listen(PORTA, () => {
  console.log("Estúdio rodando em http://localhost:" + PORTA);
  console.log("YouTube: " + (process.env.YOUTUBE_API_KEY ? "chave encontrada" : "sem chave (dados de demonstração)"));
  console.log("Claude: " + (process.env.ROTEIRO_TESTE === "1" ? "MODO DE TESTE (sem custo)" : process.env.ROTEIRO_VIA === "claude-code" ? "pelo Claude Code do computador (sua assinatura, sem chave)" : process.env.ANTHROPIC_API_KEY ? "chave encontrada (cada roteiro custa)" : "sem chave"));
});
