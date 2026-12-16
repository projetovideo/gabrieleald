// Partes comuns das funções que falam com o Claude (roteiro.js e video.js).
// O nome começa com "_" para a Vercel não publicar este arquivo como rota.
const Anthropic = require("@anthropic-ai/sdk");

const MODEL = "claude-opus-5-5";
const SUPABASE_URL = process.env.SUPABASE_URL || "https://heajmqffdwvhmjgptadq.supabase.co";
const SUPABASE_KEY = process.env.SUPABASE_KEY || "sb_publishable_CE9f6P9aAHkh6cUMQS57Dw_C8V3nCG7";

function limpar(v, max) {
  return String(v || "").replace(/\s+/g, " ").trim().slice(0, max);
}

function safeParse(s) {
  try { return JSON.parse(s); } catch (e) { return {}; }
}

function cabecalhos(token) {
  return { apikey: SUPABASE_KEY, authorization: "Bearer " + token, "content-type": "application/json" };
}

function tokenDe(req) {
  const auth = String(req.headers.authorization || "");
  return auth.startsWith("Bearer ") ? auth.slice(7).trim() : "";
}

function erroClaude(e) {
  const s = e && e.status;
  if (s === 401 || s === 403) return [503, "A chave do Claude na Vercel não foi aceita. Confira a ANTHROPIC_API_KEY e faça o Redeploy."];
  if (s === 400 && /credit|billing/i.test(String(e.message))) return [503, "A conta do Claude Console está sem saldo."];
  if (s === 429) return [503, "Muitos pedidos ao Claude agora. Tente em um minuto."];
  if (s === 529 || s >= 500) return [503, "O Claude está ocupado agora. Tente de novo em instantes."];
  return [502, "Não foi possível falar com o Claude agora. Tente de novo."];
}

// Pela API (Vercel, com ANTHROPIC_API_KEY): devolve { ok, dados } ou { recusa } ou { cortado }.
async function viaApi(sistema, formato, texto, maxTokens) {
  const client = new Anthropic();
  const msg = await client.beta.messages.stream({
    model: MODEL,
    max_tokens: maxTokens || 16000,
    betas: ["server-side-fallback-2026-07-01"],
    fallbacks: "default",
    output_config: { effort: "medium", format: { type: "json_schema", schema: formato } },
    system: sistema,
    messages: [{ role: "user", content: texto }],
  }).finalMessage();
  if (msg.stop_reason === "refusal") return { recusa: true };
  if (msg.stop_reason === "max_tokens") return { cortado: true };
  return { dados: safeParse(msg.content.filter((b) => b.type === "text").map((b) => b.text).join("")) };
}

// Só no computador: usa o Claude Code instalado e logado com a assinatura de quem roda, sem chave da API.
function viaClaudeCode(sistema, formato, texto) {
  const { spawn } = require("child_process");
  const win = process.platform === "win32";
  const args = ["-p", "--output-format", "json", "--json-schema", JSON.stringify(formato), "--tools", "", "--no-session-persistence"];
  return new Promise((ok, falha) => {
    // no Windows o claude pode ser um .cmd, que só roda pelo shell: aí cada argumento vai entre aspas
    const p = spawn("claude", win ? args.map((a) => '"' + a.replace(/"/g, '\\"') + '"') : args, { cwd: require("os").tmpdir(), shell: win });
    let saida = "", erro = "";
    const limite = setTimeout(() => p.kill(), 300000);
    p.stdout.on("data", (c) => (saida += c));
    p.stderr.on("data", (c) => (erro += c));
    p.on("error", () => falha(new Error("Não encontrei o Claude Code neste computador. Instale e entre com a sua conta (comando claude).")));
    p.on("close", () => {
      clearTimeout(limite);
      const j = safeParse(saida);
      if (j.is_error || !j.type) return falha(new Error("O Claude Code falhou: " + String(j.result || erro || "sem resposta").slice(0, 300)));
      ok(j.structured_output || safeParse(j.result));
    });
    // as regras vão junto do pedido, pela entrada: texto com várias linhas quebra a linha de comando do Windows
    p.stdin.end(sistema + "\n\n---\n\n" + texto);
  });
}

module.exports = { MODEL, SUPABASE_URL, limpar, safeParse, cabecalhos, tokenDe, erroClaude, viaApi, viaClaudeCode };
