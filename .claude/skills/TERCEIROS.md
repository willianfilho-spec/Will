# Skills de terceiros

## RE-paper-writing (35 skills de escrita científica)
- Origem: https://github.com/Research-Equality/RE-paper-writing
- Commit fixado: 4aa7e40 (2026-04-02). Atualizar só depois de nova auditoria.
- Licença: MIT (`LICENSE-RE-paper-writing`).
- Auditoria (2026-12-01): 22 scripts (~5,5 mil linhas). Nenhum acesso a variáveis de ambiente ou `.env`; rede só para arXiv, Crossref, OpenAlex, Semantic Scholar e doi.org; `subprocess` só em forma de lista para chamar LaTeX/scripts locais; sem eval, base64 ou instalação automática.
- Dependências: não instaladas. Cada skill indica o `pip install` que precisa (pymupdf, markitdown, arxiv, semanticscholar); instale com versão fixa e em ambiente virtual.
- `S2_API_KEY` (Semantic Scholar) é opcional; nunca commitá-la.
- Workflow e mapa das skills: `README-RE-paper-writing.md`.
- Para remover: apagar as pastas listadas no README e estes três arquivos.

## academic-research-skills (plugin, Imbad0202)
- Origem: https://github.com/Imbad0202/academic-research-skills, versão 3.24.5.
- Instalado como plugin de projeto (`.claude/settings.json`: `extraKnownMarketplaces` + `enabledPlugins`), fixado no commit e463920 (2026-12-01). Não é copiado para este repositório.
- Licença: **CC BY-NC 4.0, uso não comercial apenas**. Escolha do usuário em 2026-12-01 (D-008).
- Auditoria (2026-12-01), parcial: o repositório tem cerca de 500 scripts e não foi lido linha a linha. Verificados: o hook `PreToolUse` (`hooks/run_guard.sh` → `scripts/ars_write_scope_guard.py`) só lê arquivos locais, não usa rede e libera as edições e comandos da sessão principal (testado: código de saída 0); o hook `SessionStart` só anuncia o plugin. Os scripts que leem `ANTHROPIC_API_KEY`, `GEMINI_API_KEY` ou as credenciais do OpenReview são ferramentas de avaliação e calibração do autor, não chamadas pelas skills.
- Pode chamar APIs acadêmicas (Crossref, OpenAlex, arXiv, PubMed). Exige e-mail só se você o configurar; não commitá-lo.
- Para remover: apagar as duas chaves em `.claude/settings.json` ou rodar `claude plugin uninstall academic-research-skills@academic-research-skills --scope project`.

## Awesome-Scientific-Skills (catálogo, InternScience)
- Guardado como referência em `docs/referencias/awesome-scientific-skills/` (commit e67760e, MIT). Os 29 submódulos não foram baixados. Nada dali foi instalado como skill; audite a origem antes de instalar qualquer item.

## docx-editor (plugin, pablospe)
- Origem: https://github.com/pablospe/docx-editor, versão 0.9.0, plugin de projeto fixado no commit 13d99d2 (2026-11-16). Licença MIT.
- Para quê: editar DOCX com trilha de alterações e comentários, sem Word. Skill: `docx-editor:docx`.
- Auditoria (2026-12-01): ~17 mil linhas lidas por busca de padrões. Sem rede, sem eval fora do subcomando `docx-session eval` (kernel local, opcional). O único `subprocess` chama o `soffice` (LibreOffice) com lista de argumentos para validar o arquivo. Única dependência obrigatória: `defusedxml`.
- Teste (2026-12-01): criar DOCX, substituir "30 dias" por "60 dias" com `note=`; resultado com 1 `w:ins`, 1 `w:del`, autor gravado e `comments.xml` criado.
- O pacote Python **não persiste** entre sessões: antes de usar, `python3 -m venv .venv-docx && .venv-docx/bin/pip install "docx-editor[create]==0.9.0"`. Use sempre `find_text()`/`list_paragraphs()` para obter a referência do parágrafo.
- Atenção: a descrição da skill é ampla ("qualquer .docx") e pode disputar com outras skills de DOCX. Fora de escopo: cabeçalhos, rodapés, notas, caixas de texto e redação (remoção de conteúdo).
- Remover: `claude plugin uninstall docx-editor@docx-editor-marketplace --scope project`.

## Não instalados (relatório de 2026-12-01, parte 2)
- iAnonymous3000/metadata-remover (MIT, commit 2524864): aplicativo web em Rust/WASM, não é skill. Funciona como modelo de arquitetura para o `editor-pdf/`. O relatório disse que não há `fetch`; na verdade `web/sw.js` faz `fetch` do próprio service worker para cache de arquivos estáticos (benigno, mas a afirmação estava errada).
- songwenlei/metadataremover.ai (MIT, commit 0066d78): CLI Node de 18 comandos, sem SKILL.md. Código só tem constantes de URL; não encontrei `fetch`, `child_process` nem `process.env`. Agora vendorizado em `tools/metadata-toolkit/` (cópia fixada, 58 testes passando) e usado pela skill `limpar-metadados`. Dependências: @xmldom/xmldom 0.9.12, fflate, pdf-lib (instalar com `npm ci --ignore-scripts`). O CLI imprime links de propaganda de metadataremover.ai; ignore-os.

## YuanyuanMa03/academic-research-skills (subconjunto, 10 skills `nature-*`)
- Origem: https://github.com/YuanyuanMa03/academic-research-skills, commit f4f4c18 (2026-10-29), licença MIT (`LICENSE-YuanyuanMa03`). Copiadas como skills do projeto, não como plugin, porque o marketplace tem o mesmo nome do de Imbad0202 (`academic-research-skills`) e os dois colidiriam.
- Instaladas (10): `nature-writing`, `nature-polishing`, `nature-citation`, `nature-reader`, `nature-reviewer`, `nature-response`, `nature-data`, `nature-figure`, `nature-paper2ppt`, `nature-paper-to-patent`. Nenhuma declara hook ou servidor MCP. Rede só em `nature-citation` (Crossref e DOI). `nature-paper-to-patent` só chama scripts locais com `subprocess` em forma de lista.
- Removido para reduzir o repositório: as 35 imagens PNG de pré-visualização de `nature-figure/assets/figures4papers/` (24 MB). Os 24 scripts Python continuam e regeneram as figuras; as referências a essas imagens em `references/demos.md` apontam para arquivos que não existem mais.
- **NÃO instaladas (6):** `cnki-search`, `wos-search`, `sd-search`, `pm-search`, `scansci-pdf`, `nature-academic-search`. Motivos:
  - As quatro primeiras declaram um servidor MCP que roda `npx -y chrome-devtools-mcp@latest` (versão não fixada, código baixado a cada início) com opções que escondem a automação do navegador (`--disable-blink-features=AutomationControlled`), e a skill espera controlar o Chrome pessoal do usuário já logado. Isso pode violar os termos de CNKI, Web of Science e ScienceDirect e arriscar o acesso institucional.
  - `scansci-pdf` depende de um pacote externo de PyPI não auditado (`scansci-pdf`, com navegadores "stealth" opcionais e rotas de login institucional).
  - `nature-academic-search` instala dependências com `pip` sem versão fixa toda vez que o servidor inicia, e o servidor procura um diretório do Codex (`~/.codex/...`), então nem funcionaria no Claude Code.
- Para o PubMed já há o conector PubMed desta sessão, e para busca geral há Consensus, SciSpace e Elicit.

## K-Dense-AI/scientific-agent-skills (subconjunto, 9 skills)
- Origem: https://github.com/K-Dense-AI/scientific-agent-skills, tag v2.72.0 (commit 526ebce), licença MIT (`LICENSE-K-Dense`). Copiadas como skills do projeto. Não é o fork `ref-docs`, que foi descartado.
- Instaladas (9): `statistical-analysis`, `exploratory-data-analysis`, `experimental-design`, `scientific-critical-thinking`, `scientific-visualization`, `markitdown`, `markdown-mermaid-writing`, `research-grants`, `scholar-evaluation`.
- Critério: classificadas SAFE ou LOW no relatório do próprio projeto (cisco-ai-skill-scanner; relatório gerado pelo autor, não é auditoria independente) **e** úteis ao seu trabalho. As outras ~130 SAFE/LOW são de bioinformática, química e física e não foram copiadas. Não instaladas por serem CRITICAL no relatório: `autoskill`, `citation-management`, `infographics`, `latex-posters`, `literature-review`, `research-lookup`, `scientific-schematics`, `scientific-slides`. Também fora: `peer-review` (concorre com a regra de revisão de arquivos) e `scientific-writing` (concorre com RE-paper-writing e nature-writing).
- Minha auditoria: 35 scripts Python compilam; busca por rede, variáveis de ambiente, subprocess, eval e pickle não achou nada (as menções a `pickle` são para desativá-lo). Teste executado: `tabular_profile.py` sobre um CSV de exemplo (use `--root` apontando para a pasta do arquivo; sem `-I`, pois os scripts importam módulos vizinhos).
- **Alteração local:** removi de cada SKILL.md a seção "Citing Scientific Agent Skills", que manda o agente inserir uma citação ao artigo dos autores (arXiv:2609.00065) nos documentos do usuário e avisá-lo. O próprio scanner marca isso como risco de política (LOW). Ao atualizar, refaça a remoção.
- Dependências Python: não instaladas; cada skill traz o `pip install` com versão fixa (ex.: `markitdown[pdf,docx,pptx,xlsx]==0.1.8`). Use ambiente virtual.
- `scientific-critical-thinking` e `research-grants` mencionam uma figura opcional via `scientific-schematics` (não instalada) com `OPENROUTER_API_KEY`; ignore essa parte.
- `research-grants` cobre NSF, NIH, DOE, DARPA e NSTC (Taiwan), **não** editais brasileiros (CAPES, CNPq, FINEP, fundações estaduais). Use só a estrutura geral de proposta.
