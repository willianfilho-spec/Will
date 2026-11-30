/* Verificações da camada de precisão normativa do Assistente DIOAC.
   Uso: node assistente-dioac/testes/verificar-normativo.cjs [caminho/do/index.html]
   Roda com a rede bloqueada: qualquer pedido fora de file:// conta como falha. */
const path = require("path");
const { chromium } = require("playwright");
const alvo = path.resolve(process.argv[2] || path.join(__dirname, "..", "index.html"));
let ok = 0, falhas = 0;
function check(nome, cond, extra) {
  if (cond) { ok++; console.log("ok    " + nome); }
  else { falhas++; console.log("FALHA " + nome + (extra ? "  → " + String(extra).slice(0, 300) : "")); }
}
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const erros = [], rede = [];
  p.on("pageerror", (e) => erros.push(e.message));
  await p.route("**/*", (r) => (r.request().url().startsWith("file:") ? r.continue() : (rede.push(r.request().url()), r.abort())));
  await p.goto("file://" + alvo);
  async function perguntar(q) {
    return p.evaluate(async (q) => {
      document.querySelector("#newChat").click();
      const i = document.querySelector("textarea");
      i.value = q;
      i.form.requestSubmit();
      await new Promise((r) => setTimeout(r, 350));
      const bs = document.querySelectorAll(".message-row.assistant .bubble");
      const bub = bs[bs.length - 1];
      const box = bub.querySelector(".verif-box");
      const grupos = {};
      let atual = null;
      bub.querySelectorAll(".result-card .result-excerpt > *").forEach((n) => {
        if (n.tagName === "STRONG") { atual = n.textContent; grupos[atual] = []; }
        else if (n.classList.contains("nat-tag") && atual) grupos[atual].push(n.className);
      });
      const cards = [...bub.querySelectorAll(".result-list .result-card .status-chip")].map((c) => c.className);
      return {
        texto: bub.innerText,
        situacao: box ? box.className.replace("verif-box", "").trim() : null,
        grupos,
        cards,
        dica: (bub.querySelector(".direct-meta .status-chip") || {}).title || "",
        quote: (bub.querySelector(".direct-quote") || {}).textContent || "",
      };
    }, q);
  }

  let r = await perguntar("art. 145 res 1892");
  check("dispositivo conferido gera resumo 'conferido'", r.situacao === "conferido", r.situacao);
  check("bloco do dispositivo se chama 'Texto literal'", /Texto literal do dispositivo/i.test(r.texto));
  check("situação da fonte explica o limite de vigência", /não verifica revogação/.test(r.dica), r.dica);
  check("aviso orientativo e não vinculante", /não é parecer jurídico e não vincula/.test(r.texto));
  check("Modo Consulta: blocos Resposta, Fundamento, Segurança, Limitação", /Resposta[\s\S]*Fundamento[\s\S]*Segurança: Alta[\s\S]*Limitação/.test(r.texto), r.texto.slice(0, 400));
  check("fundamento traz trecho literal da norma", /Res\. 1\.892\/2019-CONSEPE, art\. 145: Art\. 145 O aproveitamento/.test(r.texto));
  check("sem caminho operacional na consulta", !/Próximos passos|Ação recomendada e unidade competente/.test(r.texto));
  check("sem critério de prevalência inventado", !/prevalece o de maior hierarquia/.test(r.texto));
  check("texto por artigo da norma não é rotulado como apoio", !/MATERIAL DE APOIO\s*\n\s*Texto original de 2019/.test(r.texto));
  check("cartões em ordem hierárquica (normativo antes de apoio)", r.cards.length && !/apoio|procedimento/.test(r.cards[0]), r.cards.join(" | "));

  r = await perguntar("trancamento de curso prazo");
  const fund = r.grupos["Fundamentação normativa"] || [];
  check("'Fundamentação normativa' só tem texto normativo", fund.every((c) => /\b(norma|texto-norma)\b/.test(c)), JSON.stringify(r.grupos));
  check("material de apoio vai para grupo próprio", Object.keys(r.grupos).some((g) => /material de apoio/.test(g)), Object.keys(r.grupos));
  check("sem dispositivo pedido: 'indicios'", r.situacao === "indicios", r.situacao);
  check("sem dispositivo: frase padrão de falta de suporte", /Não foi localizado fundamento documental suficiente nas fontes disponíveis para responder com segurança a esta questão\./.test(r.texto));
  check("sem dispositivo: segurança Baixa", /Segurança: Baixa/.test(r.texto));
  check("sem dispositivo exato: indica só o documento", /Documentos normativos a conferir \(sem dispositivo exato\)/.test(r.texto));

  r = await perguntar("perfil inicial");
  check("tema sem ato na base: 'sem-norma'", r.situacao === "sem-norma", r.situacao);
  check("sem suporte: lista fontes consultadas e documento que faltaria", /Fontes consultadas[\s\S]*Documento que faltaria/.test(r.texto));

  r = await perguntar("aproveitamento curso técnico");
  check("conflito sem base para prevalência: frase padrão", /As fontes disponíveis permitem identificar o conflito, mas não fornecem elementos suficientes/.test(r.texto));

  r = await perguntar("art. 2 da Res. 4.294/2026");
  check("ato citado fora da base: 'sem-ato'", r.situacao === "sem-ato", r.situacao);
  check("ato fora da base não é conferido", !/Texto literal do dispositivo/.test(r.texto));

  r = await perguntar("art. 3");
  check("ato não informado é declarado como limite", /Premissa: o ato não foi informado/.test(r.texto));
  check("texto literal começa no artigo (sem cabeçalho do PDF)", /^\s*Art\.?\s*3/.test(r.quote), r.quote.slice(0, 80));
  check("não repete o mesmo ato em 'Outros atos'", !/Outros atos normativos[^.]*Res\. 1\.892\/2019-CONSEPE/.test(r.texto));

  r = await perguntar("art. 131 § 4º res 1892");
  check("dispositivo alterado não aparece como simplesmente 'conferido'", r.situacao === "conferido-alterado", r.situacao);
  check("alteração conhecida aparece no resumo", /Alteração registrada: Res\. 4\.347\/2026/.test(r.texto));
  check("pede a data do fato quando a redação aplicável é indefinida", /Informe a data do fato/.test(r.texto));
  check("redação indefinida: segurança Baixa e duas redações no fundamento", /Segurança: Baixa — lacuna/.test(r.texto) && /redação dada pela Res\. 4\.347/.test(r.texto));
  r = await perguntar("art. 131 § 4º res 1892 deferido em 10/05/2026");
  check("com data, indica a redação nova", /aplica-se a redação nova/.test(r.texto));
  check("com data, a resposta cita a redação nova com segurança Alta", /Segurança: Alta/.test(r.texto) && /exceto nas seguintes hipóteses/.test(r.texto));

  r = await perguntar("xyzqwk");
  check("sem resultado: não arrisca resposta", /não arrisco uma resposta/.test(r.texto));

  await perguntar("art. 145 res 1892");
  const avisos = await p.evaluate(async () => {
    const bs = document.querySelectorAll(".message-row.assistant .bubble");
    const btn = [...bs[bs.length - 1].querySelectorAll("button")].find((x) => /Usar em documento/.test(x.textContent));
    btn.click();
    await new Promise((r) => setTimeout(r, 300));
    return (document.querySelector("#dc_avisos") || {}).innerText || "";
  });
  check("documento traz ressalva de conferência de vigência", /Antes de assinar, confira no texto oficial/.test(avisos), avisos);

  check("nenhum erro de página", !erros.length, erros.join(" | "));
  check("nenhum acesso à rede", !rede.length, rede.join(" | "));
  await b.close();
  console.log("\n" + ok + " ok, " + falhas + " falha(s)");
  process.exit(falhas ? 1 : 0);
})();
