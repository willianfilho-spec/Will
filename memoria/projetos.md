# Projetos

Atualizado em: 2026-12-03
Um bloco por projeto: objetivo, local, estado, próximos passos. Estado vem de evidência (commit, teste, README); quando não houver, dizer "não verificado".

## Folha Clara (editor de PDF no navegador)
- Local: `editor-pdf/`; análise em `docs/editor-pdf/analise.md`; testes em `tools/verificar-fluxos/editor-pdf.json`.
- Objetivo: anotar, baixar e extrair texto/páginas/imagens de PDF sem enviar arquivo a servidor.
- [2026-11-17] Estado: entregue no PR #7 (commit 9fa2068, 2026-10-31). Próximos passos: não registrados — origem: git log e README; confiança: alta

## Editor do Guia SIGAA
- Local: `guia-sigaa-editor/`; publicação via `.github/workflows/pages.yml`.
- [2026-11-17] Estado: entregue no PR #5 (commit 490a335, 2026-10-27). Situação atual da publicação no GitHub Pages: não verificada — origem: git log; confiança: média

## Assistente de análise normativa
- Local: `assistente-analise-normativa.md` (prompt com formatos de saída por modo).
- [2026-11-17] Estado: adicionado em 2026-10-06; uso real não registrado — origem: git log; confiança: alta

## Ferramenta verificar-fluxos
- Local: `tools/verificar-fluxos/` (testes de fluxo com Playwright descritos em JSON), usada pelo agente `replicador-software`.
- [2026-11-17] Estado: em uso pelos projetos acima — origem: arquivos do repositório; confiança: média

## Sistema de memória persistente
- Local: `CLAUDE.md`, `memoria/`, `.claude/hooks/memoria.py`, `.claude/settings.json`, `.claude/skills/salvar-memoria/`.
- [2026-11-17] Estado: implementado, testado em sessões novas e incorporado à `main` (P-002 concluída). Próximo passo: nenhum obrigatório; acompanhar se o lembrete do hook Stop ajuda ou incomoda — origem: esta sessão; confiança: alta

## Assistente DIOAC (busca local na base normativa da graduação)
- Local: `assistente-dioac/index.html` (arquivo único), publicado no GitHub Pages (D-006, 2026-11-26). Até 2026-11-25 ficava fora do repositório (substituída por D-006). Código-fonte modular só no pacote zip.
- [2026-11-25] Estado: v2 completado (pasta vendor com JSZip 3.10.1 e pdf.js 3.11.174), visual revisado e base na versão 2026-11-25.6; busca prioriza o ano/semestre citado; 13 testes de navegador aprovados (Playwright) — origem: esta sessão; confiança: alta
- [2026-11-25] Acesso sem instalação: arquivo único Assistente-DIOAC.html (abre com dois cliques) e web app publicado como artefato privado no claude.ai (PDF gerado no navegador; downloads com confirmação). Nada publicado em repositório público — origem: pedido do usuário; confiança: alta
- [2026-11-25] Versão 3 entregue (zip privado): consulta estruturada por dispositivo com redação aplicável por data, análise de casos em cinco temas com regras explícitas, editor de despacho/parecer/minuta/relatório e PDF pela impressão do navegador; base 2026-11-25.8; 59 de 59 verificações automáticas com a rede bloqueada. Envio à planilha passou a ser só por ação explícita — origem: esta sessão; confiança: alta
- [2026-11-25] Base 2026-11-25.7: o Manual do Coordenador 2026 na base passou a ser a versão final revisada (PPTX, 75 slides), no lugar do PDF — origem: arquivo enviado pelo usuário; confiança: alta
- [2026-11-25] Regra de conteúdo: o Manual do Coordenador SIGAA 2026 é a única referência para o Portal da Coordenação; o guia de 2023 saiu da base. Fontes secundárias entram como "material de apoio", com nota de conferência quando a citação não bate com a norma — origem: pedido do usuário; confiança: alta
- [2026-11-25] Calendário 2027 entrou como minuta sem número; substituir quando a resolução for publicada — origem: arquivo enviado; confiança: alta

## Concurso IA Pro (app Streamlit de preparação para concursos)
- Local: código-fonte original em `willianfilho-spec/Concurso-IA-pro` (branch main, implantado no Streamlit Cloud, app privado: exige login do Streamlit); correções mescladas na `main` em 2026-12-03 (commit 75449c6; branch `correcoes-teste-interface` mantida).
- [2026-12-03] Estado: testado com pytest e `AppTest` do Streamlit 1.68 (20 testes passam; os testes de regressão falham no código original). Corrigidos 9 problemas (o 9º: exceção ao responder questão com gabarito validado, causada por if/else de uma linha com `st.success`/`st.error`; só foi achado porque o teste conferiu `at.exception` após responder) (o do código de acesso com acento já estava corrigido na main do GitHub, à frente do ZIP): gabarito lia prosa, edital engolia regras finais, plano repetia um tópico, re-resposta inflava o domínio, backup incompleto quebrava o app, `use_container_width` obsoleto, truncamento da IA sem aviso. Não testado: navegador real, Windows, API OpenAI, hospedagem — origem: esta sessão; confiança: alta
- [2026-12-03] Adicionado: importação Certo/Errado (Cebraspe) e gabarito C/E; limite diário global de IA (`MAX_AI_CALLS_PER_DAY`, 200) e atraso de 1 s por código de acesso errado. Dependências fixadas nas versões testadas (streamlit 1.68.0, openai 2.54.0, pypdf 6.21.4, python-docx 1.2.0), validadas com instalação nova e 20 testes em Python 3.11–3.14, para evitar quebra de build no Streamlit Cloud (não testado na hospedagem). Lacunas conhecidas: dados somem sem backup; os limites reiniciam quando o servidor reinicia; conteúdo jurídico da IA sem conferência; extrator de itens Certo/Errado heurístico (número no início de linha divide o item) — origem: esta sessão; confiança: alta
- [2026-12-03] Ambiente de nuvem: a rede é limitada por lista de hosts e o Streamlit usa WebSocket, que o proxy não suporta; por isso a interface só se testa com `AppTest`, não com navegador remoto — origem: esta sessão; confiança: média

