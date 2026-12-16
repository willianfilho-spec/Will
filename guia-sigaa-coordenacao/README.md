# Guia SIGAA — Coordenação de Curso (DIOAC | PROEN | UFMA | 2026)

Manual institucional em **A4 vertical (21,00 cm × 29,70 cm)**, montado com o grid,
a paleta, a tipografia e os cinco templates do modelo oficial
*GUIA SIGAA — DIOAC | PROEN | UFMA*.

## Arquivos

| Arquivo | O que é |
|---|---|
| `Guia_SIGAA_Coordenacao.pdf` | **Entrega principal** — 13 páginas A4 verticais, pronto para impressão |
| `Guia_SIGAA_Coordenacao.html` | Fonte do PDF; posicionamento absoluto em centímetros, `@page size:A4 portrait; margin:0` |
| `ESPECIFICACAO_EDITORIAL.md` | Memorial página por página da versão produzida: Template (A–E), cor exata do eixo, textos dos blocos e dimensões do espaço reservado para a Tela do SIGAA |
| `COMANDO_GERAR_GUIA_SIGAA_DA_REFERENCIA.md` | Prompt mestre reutilizável para extrair e gerar uma versão equivalente ao PDF de referência de 43 páginas, com mapa de conteúdo e especificação visual |
| `gerar.py` | Fonte única de verdade (dados + CSS + HTML + memorial). Altere aqui, não no HTML |
| `gerar_pdf.mjs` | Impressão do HTML em PDF com Chromium headless |
| `verificar.py` | 66 verificações executáveis de geometria, paleta, templates, numeração e PDF (58 de HTML/asset + 8 de PDF quando `pypdf` está instalado) |
| `assets/` | `logo60-capa.png`, `logo60-selo.png` (marca UFMA 60 ANOS) e as fontes métricas de substituição |

## Como usar

- **Imprimir / salvar em PDF:** abra `Guia_SIGAA_Coordenacao.html` no Chrome ou Edge,
  `Ctrl+P`, destino "Salvar como PDF", **Margens: nenhuma**, **Plano de fundo: ativado**,
  escala 100%. O `@page` já define A4 vertical sem margens.
- **Regenerar tudo:**
  ```bash
  python3 gerar.py
  CHROME_MODULES=/caminho/da/pasta-com-node_modules node gerar_pdf.mjs
  python3 verificar.py
  ```
  Dependências do PDF: `npm install puppeteer-core @sparticuz/chromium`.
  Para validar também a estrutura e os textos do PDF, instale `pypdf` com
  `python3 -m pip install pypdf`; sem ele, `verificar.py` executa as 58 checagens
  de HTML e assets, mas pula as checagens específicas do PDF.
- **Trocar as capturas:** substitua os retângulos pontilhados `data-reserva="tela-sigaa"`
  por `<img>` mantendo `left/top/width/height`. As medidas estão no HTML e no memorial.

## Estrutura das 13 páginas

| Pág. | Template | Conteúdo | Cor do eixo |
|---|---|---|---|
| 01 | A | Capa | não se aplica (`#5E0C2A`) |
| 02 | B | Equipe técnica | não se aplica |
| 03 | C | Sumário visual 2×3 + Apresentação | 6 cores dos eixos |
| 04 | E | Etapas do Plano de Estudos (4 cards + fluxo) | `#12A5A6` |
| 05 | D | Homologar nome social | `#7D1237` |
| 06 | D | Atualizar dados pessoais | `#7D1237` |
| 07 | D | Aproveitamento de estudos | `#12A5A6` |
| 08 | D | Analisar plano de estudos do discente | `#12A5A6` |
| 09 | D | Solicitar turma | `#D9A441` |
| 10 | D | Matricular aluno ativo | `#2E7D59` |
| 11 | D | Gestão de atividades | `#B33A4B` |
| 12 | D | Consulta avançada | `#6B6B6B` |
| 13 | D | Fórum e atendimento ao aluno (2 telas empilhadas) | `#7D1237` |

## Origem do conteúdo (sem invenção)

- **Roteiros, caminhos no SIGAA, passos, regras e normas:** *Manual do Coordenador
  SIGAA 2026 — versão final* (PROEN/UFMA), disponível na base do Assistente DIOAC
  neste repositório (`assistente-dioac/index.html`), complementado pelos roteiros de
  aproveitamento de estudos, plano de estudos e disciplina isolada.
- **Expediente, selo e padrão editorial:** *Guia SIGAA — Discente de Graduação*
  (`guia-modelo.html` e `Guia_SIGAA_Discente_sumario_interativo.pdf`, no Drive do projeto)
  e os arquivos nativos `logo60-capa.png` / `logo60-selo.png` da pasta `assets/` do modelo.

## Divergências declaradas (não são alterações de grid)

1. **Capturas de tela:** as 36 imagens extraídas do PDF do discente mostram o Portal do
   Discente. Como este guia é do Portal da Coordenação, nenhuma foi reaproveitada: cada
   página D traz o espaço reservado com dimensões exatas (18,08 × 11,30 cm, ou
   18,08 × 4,30 cm nas duas etapas) e a legenda `Fonte: SIGAA, 2026`.
2. **Marca institucional:** a capa e o selo usam os arquivos nativos oficiais
   `logo60-capa.png` e `logo60-selo.png` baixados da pasta `assets/` do modelo no
   Google Drive (1718 × 1494 px, RGBA transparente). A proporção 1,15 coincide com as
   caixas de 9,89 × 8,60 cm e 1,85 × 1,61 cm; não há recorte, distorção ou sobra.
   A marca provisória extraída do app foi substituída pelos originais.
3. **Fontes no PDF Linux:** `Arial` é renderizado com `Liberation Sans` (métrica
   compatível) e `Lucida Handwriting` com o itálico da mesma família. Em um navegador
   com as fontes instaladas, a composição usa as fontes originais do modelo.
4. **Equipe técnica:** foram mantidos os nomes públicos do expediente do guia do
   discente (Reitoria, PROEN, DIOAC e equipe), por serem os mesmos responsáveis
   institucionais. Se a Coordenação quiser outro expediente, edite `AUTORIDADES` e
   `EQUIPE_DIOAC` em `gerar.py`.

## Verificação executada

`python3 verificar.py` → **66 verificações aprovadas, 0 falhas**: A4 vertical,
13 páginas, sequência de templates, três faixas do cabeçalho com medidas e cores
exatas, selo e rodapé em todas as internas, numeração 02–13, grade rígida 2×3 do
sumário, logos originais RGBA, 36 badges, 9 rótulos/legendas de tela, 10 espaços
reservados, seis cores de eixo aplicadas, fluxograma de 18,09 cm e PDF com 13 páginas
A4. Além disso, `gerar_pdf.mjs` verifica que nenhum texto exceda os retângulos antes
de exportar; na inspeção atual, **0 elementos com overflow**.
