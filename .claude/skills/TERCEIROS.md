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
