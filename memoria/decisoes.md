# Decisões

Atualizado em: 2026-12-01
Formato: ID, data, decisão, justificativa, alternativas, consequências, status (vigente | substituída por D-XXX). Nunca apagar; substituir.

## D-001 [2026-11-17] Memória vive no repositório git
- Decisão: arquivos Markdown em `memoria/`, `CLAUDE.md` na raiz e hooks em `.claude/settings.json`, tudo versionado.
- Justificativa: as sessões rodam em containers efêmeros; `~/.claude` (memória global e hooks do usuário) é descartado ao fim. O clone do repositório é a única coisa que reaparece em toda sessão.
- Alternativas: `~/.claude/CLAUDE.md` (perdido a cada sessão); conectores externos como Notion (dependem de autenticação e de rede; não testados aqui).
- Consequências: a memória só persiste depois de commit + push; o git dá histórico e reversão de graça.
- Status: vigente. Origem: diagnóstico do ambiente; confiança: alta.

## D-002 [2026-11-17] Política de repositório público
- Decisão: só registrar o que poderia ser publicado; verificador bloqueia e-mail, CPF, telefone, tokens e senhas.
- Justificativa: `willianfilho-spec/Will` é público.
- Alternativas: migrar a memória para um repositório privado (avaliada e descartada em D-004).
- Consequências: `pessoas.md` não foi criado; contexto pessoal fica limitado.
- Status: vigente. Origem: verificação da visibilidade do repositório; confiança: alta.

## D-003 [2026-11-17] Automação mínima: dois hooks
- Decisão: `SessionStart` mostra o estado da memória e guarda o commit inicial; `Stop` pede revisão uma única vez por sessão, só se houve mudança no projeto sem mudança na memória. A consolidação em si é feita pelo Claude seguindo a skill `salvar-memoria`.
- Justificativa: um hook de comando não lê a conversa de forma confiável nem resume conteúdo; quem pode decidir o que é durável é o modelo. `SessionEnd` não pode pedir nada ao Claude e, na nuvem, o container pode ser recolhido sem evento.
- Alternativas: gravar transcrições inteiras (crescimento ilimitado, risco de vazar dados num repositório público); lembrete a cada resposta (ruído).
- Status: vigente. Origem: análise da documentação de hooks e do ambiente; confiança: alta.

## D-004 [2026-11-17] Memória permanece neste repositório público (encerra P-001)
- Decisão: manter `memoria/` em `willianfilho-spec/Will`, sob a política de D-002. Decidida pelo Claude a pedido do usuário ("decida").
- Justificativa: (1) o workflow `pages.yml` publica `guia-sigaa-editor/` e `editor-pdf/` a partir da `main`; tornar o repositório privado exigiria plano pago para manter o GitHub Pages; (2) memória em outro repositório não é carregada automaticamente nas sessões deste, porque `CLAUDE.md` só importa arquivos do clone; cada sessão teria de anexar o outro repositório; (3) a automação já testada funciona aqui.
- Alternativas: repositório privado só para memória; tornar este repositório privado.
- Consequências: a memória continua restrita a informação publicável. Reabrir esta decisão se surgir necessidade real de guardar contexto sensível.
- Status: vigente. Origem: análise do repositório; confiança: alta.

## D-005 [2026-11-17] Exceção à declaração de autoria humana (encerra P-003)
- Decisão: registrar em `Human-Written Declaration` que `CLAUDE.md`, `memoria/` e `.claude/` são mantidos com auxílio de IA e ficam fora do compromisso de autoria humana.
- Justificativa: manter a declaração verdadeira. Aprovado pelo usuário.
- Status: vigente. Origem: pedido do usuário; confiança: alta.

## D-006 [2026-11-26] Assistente DIOAC publicado na íntegra no GitHub Pages
- Decisão: publicar o Assistente DIOAC v3 completo (base com minuta do Calendário 2027 e documentos internos) em `assistente-dioac/`, servido pelo GitHub Pages deste repositório público. Decidido pelo usuário após aviso explícito dos riscos.
- Justificativa: acesso por link público, sem login nem instalação.
- Alternativas: edição pública só com atos oficiais (recomendada e recusada); link privado no claude.ai; arquivo único local.
- Consequências: a base fica aberta e indexável. Substitui, para este app, a decisão de 25/11/2026 de mantê-lo fora do repositório. A política de D-002 continua valendo para `memoria/`.
- Status: vigente. Origem: pedido do usuário; confiança: alta.

## D-007 [2026-11-28] Graphify e plugin EGM instalados por script de setup do ambiente
- Decisão: instalar o Graphify (`uv tool install graphifyy` + `graphify install`) e o plugin Elephant-Goldfish Model (`egm@egm`, marketplace `google/elephant-goldfish-model`) por script de setup do ambiente de nuvem pessoal "computador", não por arquivos do repositório.
- Justificativa: os containers são descartáveis; o script reinstala as duas ferramentas em toda sessão nova sem alterar este repositório público.
- Alternativas: instalar a cada sessão manualmente; criar um ambiente novo.
- Consequências: comandos testados isoladamente nesta sessão (Graphify num projeto de exemplo, um revisor EGM num rascunho). O script completo não foi provado: só roda na próxima sessão com container novo. Conferir com `graphify --help` e `claude plugin list`. `/graphify .` e `graphify claude install` não foram rodados neste repositório.
- Status: vigente. Origem: pedido do usuário; confiança: alta.

## D-008 [2026-12-01] Skills de pesquisa acadêmica instaladas e regra de uso
- Decisão: instalar (1) RE-paper-writing (35 skills, MIT, commit 4aa7e40), copiado para `.claude/skills/`; (2) academic-research-skills de Imbad0202 (plugin de projeto, CC BY-NC 4.0, fixado no commit e463920); (3) Awesome-Scientific-Skills só como catálogo em `docs/referencias/`. Usar essas skills sempre que o usuário pedir revisão bibliográfica ou revisão de um arquivo (regra no `CLAUDE.md`).
- Justificativa: auditoria do relatório de 2026-12-01 conferida contra os repositórios. RE-paper-writing passou na auditoria completa dos scripts; o plugin teve auditoria parcial (hooks e padrões de risco).
- Alternativas: academic-research-skills de YuanyuanMa03 (MIT, mais enxuto, foco em CNKI/WoS/Nature), recusada pelo usuário em favor do pipeline completo; fork ref-docs/scientific-agent-skills (desatualizado, descartado); K-Dense-AI upstream (não pedido).
- Consequências: o plugin é só para uso não comercial. Na próxima sessão, conferir se o plugin reinstala sozinho a partir de `.claude/settings.json` (container novo). Atualizações exigem nova auditoria. Detalhes: `.claude/skills/TERCEIROS.md`.
- Status: vigente. Origem: pedido do usuário; confiança: alta.

## D-009 [2026-12-01] docx-editor instalado como plugin; ferramentas de metadados não instaladas
- Decisão: instalar o plugin `docx-editor` (pablospe, MIT, commit 13d99d2) em escopo de projeto. Não instalar `metadata-remover` (aplicativo web, não é skill) nem `metadataremover.ai` (CLI sem skill) por ora.
- Justificativa: só o docx-editor traz uma skill pronta; o teste de edição com trilha de alterações passou. Os outros dois exigiriam escrever uma skill nova, fora do pedido.
- Alternativas: copiar o CLI para `tools/` e escrever uma skill de checagem de metadados antes de publicar no GitHub Pages (útil, pois D-006 publica o assistente DIOAC); aguarda decisão do usuário.
- Consequências: o pacote Python precisa ser instalado a cada sessão (instruções em `.claude/skills/TERCEIROS.md`). Conferir na próxima sessão se o plugin reinstala sozinho.
- Status: vigente. Origem: pedido do usuário; confiança: alta.

## D-010 [2026-12-01] Skills próprias de metadados e despacho; mapa de uso no CLAUDE.md
- Decisão: copiar o CLI `songwenlei/metadataremover.ai` (commit 0066d78) para `tools/metadata-toolkit/` e criar as skills `limpar-metadados` e `despacho-docx`, mais o script `tools/varrer-metadados.sh` e o mapa de uso em `CLAUDE.md`.
- Justificativa: pedido do usuário, atendendo à proposta feita após D-009; o repositório é público (D-002) e publica o assistente DIOAC (D-006).
- Alternativas: instalar YuanyuanMa03 para CNKI/WoS (não escolhido pelo usuário, que optou por Imbad0202); usar o `iAnonymous3000/metadata-remover` (aplicativo web, não vendorizado).
- Consequências: testado em DOCX com revisão e comentário e em PDF. A limpeza zera propriedades e anonimiza autores de revisões e comentários, mas não remove conteúdo nem objetos embutidos. `npm ci` precisa rodar a cada sessão. Não testado: abrir o DOCX limpo no Word real.
- Status: vigente. Origem: pedido do usuário; confiança: alta.



## D-011 [2026-12-01] Subconjunto do YuanyuanMa03 instalado; skills de busca em bases pagas não instaladas
- Decisão: copiar 10 skills `nature-*` (commit f4f4c18, MIT) para `.claude/skills/`. Não instalar `cnki-search`, `wos-search`, `sd-search`, `pm-search`, `scansci-pdf` e `nature-academic-search`.
- Justificativa: o usuário pediu para instalar o YuanyuanMa03. A auditoria mostrou que as seis excluídas executam `npx -y ...@latest` sem versão fixa com opções para esconder a automação do navegador, dependem de pacote externo não auditado ou instalam pip sem versão ao iniciar. O marketplace também tem o mesmo nome do de Imbad0202, o que impediria instalar os dois como plugins.
- Alternativas: instalar tudo como plugin (recusada: colisão de nome e risco); fixar a versão do `chrome-devtools-mcp` e instalar as de busca com autorização do usuário (aberta).
- Consequências: CNKI e Web of Science seguem sem skill de busca. Removidos 24 MB de imagens PNG de `nature-figure` para não inchar o repositório público. Decisão pendente do usuário: se quer as seis, com versão do MCP fixada e ciência do risco de termos de uso.
- Status: vigente. Origem: pedido do usuário e auditoria desta sessão; confiança: alta.

## D-012 [2026-12-01] Subconjunto do K-Dense instalado; skills de busca em CNKI/WoS definitivamente fora
- Decisão: copiar 9 skills do K-Dense-AI/scientific-agent-skills (tag v2.72.0, MIT) para `.claude/skills/`; **não** instalar as quatro skills de busca (cnki, wos, sd, pm) nem scansci-pdf e nature-academic-search. O usuário disse "não instale" e "não prossiga com isso" duas vezes.
- Justificativa: pedido de instalar "o que for viável". Viáveis foram as classificadas SAFE/LOW no relatório do projeto e úteis ao trabalho do usuário (estatística, desenho de estudo, visualização, conversão para Markdown, diagramas, fomento). Preferi poucas a 140, para não encher o contexto com skills de bioinformática.
- Alternativas: instalar o repositório inteiro (recusada: ruído e bloat); instalar `peer-review` e `scientific-writing` (recusadas: conflito com as regras já gravadas).
- Consequências: removida de cada cópia a seção que mandava citar o artigo dos autores nos documentos do usuário. O relatório de segurança é do próprio autor, não independente. Testado: compilação de 35 scripts e execução de `tabular_profile.py`; as demais skills só foram lidas.
- Status: vigente. Origem: pedido do usuário; confiança: alta.

