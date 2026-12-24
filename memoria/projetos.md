# Projetos

Atualizado em: 2026-12-23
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
- [2026-12-03] Interface: paleta vinho original mantida, com a logo UFMA 60 anos. "Atualizar base" guarda as importações no navegador (localStorage) e exporta pacote .json; não altera a base publicada. Testado no navegador com arquivo .md e pacote; importação de PDF/DOCX não testada nesta mudança — origem: pedido do usuário e testes da sessão; confiança: alta
- [2026-11-25] Calendário 2027 entrou como minuta sem número; substituir quando a resolução for publicada — origem: arquivo enviado; confiança: alta

## Envio de Natal (Apps Script)
- Local: `tools/envio-natal/` (`Codigo.gs`, `README.md`, `testes/teste-codigo.js`, `.gitignore`).
- Objetivo: mensagem individual de Natal aos parceiros da DIOAC, agendada para 24/12 às 19h no fuso America/Fortaleza, enviada a partir da conta institucional da Diretoria.
- [2026-12-23] Estado: script e passo a passo entregues; 26 testes de lógica aprovados no Node com serviços simulados (planilha, Gmail, agendador); aceita planilha montada à mão ou exportação do Google Contacts. Cartão de Natal desenhado em HTML pelo próprio script, dentro do corpo do e-mail, sem imagem externa; prévia gerada pelo próprio código em `previa-do-cartao.html`. Lista de parceiros recebida como exportação do Google Contacts (45 contatos, todos @ufma.br, sem duplicidade); texto da mensagem aprovado pelo usuário. Ensaio geral com a lista real: 45 envios, 45 com cartão e saudação, 0 vazamentos de endereço entre destinatários, HTML de ~2,5 KB por e-mail. Pendente: importar o .csv no Google Planilhas, colar o código na conta da DIOAC, autorizar, rodar o teste controlado e criar o gatilho — origem: esta sessão; confiança: alta
