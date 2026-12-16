# ESPECIFICAÇÃO EDITORIAL — GUIA SIGAA | COORDENAÇÃO DE CURSO

**Modelo reproduzido:** GUIA SIGAA — DIOAC | PROEN | UFMA (30 páginas, sumário interativo).
**Formato:** A4 vertical, 21,00 cm × 29,70 cm. `@page { size: A4 portrait; margin: 0 }`.
**Tipografia:** Arial (Regular/Bold) em todos os blocos; `Lucida Handwriting` 18 pt apenas na frase da capa.
**Gerado por:** `gerar.py` (o HTML e este memorial saem da mesma estrutura de dados).

## Travas globais (presentes em todas as páginas)

| Elemento | x | y | Largura | Altura | Cor / tipo |
|---|---|---|---|---|---|
| Página | 0,00 | 0,00 | 21,00 cm | 29,70 cm | capa `#5E0C2A`; internas `#FCFBF8` |
| Faixa 1 | 0,00 | 0,00 | 21,00 cm (100%) | 0,24 cm | `#D9A441` |
| Faixa 2 | 0,00 | 0,24 | 14,07 cm (67%) | 0,20 cm | `#7D1237` |
| Faixa 3 | 0,00 | 0,42 | 11,80 cm (56%) | 0,20 cm | `#12A5A6` |
| Rótulo "GUIA SIGAA" | 1,27 | 0,97 | — | 0,40 cm | Arial Bold 9 pt, `#6B6B6B` |
| Selo UFMA 60 ANOS (1966–2026) | 17,88 | 1,05 | 1,85 cm | 1,61 cm | `assets/logo60-selo.png` |
| Barra do rodapé | 0,00 | 28,80 | 21,00 cm | 0,90 cm | `#5E0C2A` |
| Texto do rodapé | 1,27 | centralizado na barra | — | — | "DIOAC | PROEN | UFMA", Arial Bold 9 pt, `#FFFFFF` |
| Numeração | 17,08 | centralizado na barra | 2,66 cm | — | 2 dígitos, Arial Bold 10,5 pt, `#D9A441`, alinhada à direita |

**Cores oficiais por eixo (correspondência travada):**

| Eixo | Cor |
|---|---|
| 1. DADOS CADASTRAIS E COMUNICAÇÃO | `#7D1237` |
| 2. REGULARIZAÇÃO ACADÊMICA | `#12A5A6` |
| 3. TURMAS | `#D9A441` |
| 4. MATRÍCULAS | `#2E7D59` |
| 5. ATIVIDADES | `#B33A4B` |
| 6. CONSULTAS | `#6B6B6B` |

**Blocos estruturais do Template D (medidas idênticas em todas as páginas D):**

| Bloco | x | y | Largura | Altura | Estilo |
|---|---|---|---|---|---|
| Breadcrumb do eixo | 1,27 | 2,06 | 18,46 cm | 0,50 cm | Arial Bold 10 pt, CAIXA ALTA, cor do eixo |
| Título da funcionalidade | 1,27 | 2,95 | 18,46 cm | 1,20 cm | Arial Bold 24 pt, `#191919` |
| Caixa CAMINHO NO SIGAA | 1,27 | 4,64 | 18,46 cm | 1,32 ou 1,85 cm | `#F2EEE6`, sem borda |
| Rótulo CAMINHO NO SIGAA | 1,85 | centralizado | — | — | Arial Bold 9 pt, `#6B6B6B` |
| Caminho | 5,55 | centralizado | 13,90 cm | — | Arial Bold 10,5 pt, `#7D1237` |
| Rótulo COMO FAZER | 1,27 | 7,49 | 18,46 cm | 0,40 cm | Arial Bold 9 pt, `#6B6B6B` |
| Badge do passo | — | — | 0,88 cm | 0,80 cm | `#7D1237`, número branco 10,5 pt |
| Passos (coluna única) | 1,27 | 8,10 + (n−1)×1,55 | 7,00 cm | 1,50 cm | título Bold 10,5 pt `#191919`; descrição 10,5 pt `#6B6B6B` |
| Passos (grade 2 colunas) | 1,27 / 10,83 | 8,10 / 10,55 | 8,85 cm | 2,25 cm | idem, sem caixa lateral |
| Caixa lateral de destaque | 11,93 | 8,10 | 7,50 cm | 2,60 / 2,70 / 5,60 cm | `#FFF9EE`, borda `#E2DACD`, filete 0,22 cm |
| Rótulo TELA DO SIGAA | 1,27 | 15,20 | 18,46 cm | 0,42 cm | Arial Bold 9 pt, `#7D1237` |
| Legenda | 1,27 | 27,60 | 18,46 cm | 0,45 cm | "Fonte: SIGAA, 2026", Arial 10,5 pt, `#6B6B6B` |

---

## PÁGINA 01 — Template A (CAPA)

- **Template:** A. **Cor do eixo temático:** não se aplica (fundo `#5E0C2A`).
- **Logo:** "UFMA 60 ANOS" em x=5,56 cm, y=2,25 cm, 9,89 cm × 8,60 cm (`assets/logo60-capa.png`).
- **Título exato:** `GUIA SIGAA — COORDENAÇÃO` — x=1,27 cm, y=12,00 cm, largura=18,46 cm, Arial Bold 32 pt, `#FFFFFF`, centralizado.
- **Tarja:** x=5,49 cm, y=13,95 cm, 11,22 cm × 1,17 cm, `#D9A441`; texto exato `COORDENAÇÃO DE CURSO DE GRADUAÇÃO`, Arial Bold 14 pt, `#7D1237`, centralizado.
- **Frase cursiva:** x=1,27 cm, y=15,75 cm, largura=18,46 cm, `Lucida Handwriting` 18 pt, `#F4E7DF`; texto exato `Orientações práticas para a gestão acadêmica`.
- **Assinatura:** x=1,27 cm, y=27,50 cm, largura=18,46 cm, Arial Bold 9 pt, `#FFFFFF`; texto exato `DIOAC | PROEN | UFMA | 2026`.
- **Tela do SIGAA:** não se aplica ao Template A.

## PÁGINA 02 — Template B (EQUIPE TÉCNICA / EXPEDIENTE)

- **Template:** B. **Cor do eixo temático:** não se aplica; título `#191919`. Cabeçalho e rodapé fixos aplicados; numeração `02`.
- **Título exato:** `EQUIPE TÉCNICA` — x=5,24 cm, y=2,99 cm, largura=10,52 cm, Arial Bold 18 pt, centralizado.
- **Blocos (x=1,27 cm, largura=18,46 cm, centralizados; nome em CAIXA ALTA Arial Bold 12 pt `#7D1237`; cargo Arial 11 pt `#333333`):**

| Nome exato | Cargo exato | y |
|---|---|---|
| FERNANDO CARVALHO SILVA | Reitor | 5.30 cm |
| LEONARDO SILVA SOARES | Vice-Reitor | 6.85 cm |
| ROMILDO MARTINS SAMPAIO | Pró-Reitor de Ensino | 8.40 cm |
| KÁTIA SIMONE TEIXEIRA DA SILVA DE LA SALLES | Diretora de Organização Acadêmica - DIOAC | 9.95 cm |

- **Rótulo da equipe:** `EQUIPE DA DIOAC/PROEN` (Arial Bold 12 pt, `#7D1237`), y=11.95 cm.
- **Equipe técnica (nomes exatos, em CAIXA ALTA, 10,5 pt, linhas centralizadas):**
  - `ALESSANDRA KARLA OLIVEIRA AMORIM MUNIZ`
  - `ANA PAULA DE ALBUQUERQUE MARTINS`
  - `FRANCISCO DAS CHAGAS DE MESQUITA COSTA`
  - `IZABELLA DOS SANTOS JANSEN FERREIRA DE OLIVEIRA`
  - `JORGE HENRIQUE MARIANO CAVALCANTE`
  - `JOSÉ RIBAMAR ARANHA FILHO`
  - `KEILA CRISTINA RIBEIRO VALE`
  - `KELLEN REGINA MORAES COIMBRA`
  - `MIREYA SUSI RIBEIRO FERNANDES`
  - `ROBERTA LILLYAN RODRIGUES REIS`
  - `WILLIAN BARBOSA FILHO`
- **Caminho / Passos / Caixa de destaque / Tela do SIGAA:** não se aplicam ao Template B.

## PÁGINA 03 — Template C (SUMÁRIO VISUAL EM CARDS + APRESENTAÇÃO)

- **Template:** C. Cabeçalho e rodapé fixos aplicados; numeração `03`.
- **Título exato:** `CONHEÇA OS PRINCIPAIS TÓPICOS DO GUIA` — x=1,27 cm, y=3,60 cm, Arial Bold 22 pt, `#7D1237`.
- **Grade rígida:** 2 colunas × 3 linhas; cards brancos `#FFFFFF`, borda `#E2DACD`, 8,85 cm × 5,55 cm; colunas x=1,27 / 10,88 cm; linhas y=5,50 / 11,60 / 17,70 cm; tarja superior de 0,32 cm na cor do eixo; título Arial Bold 13 pt na cor da tarja; subtópicos Arial Regular 12 pt `#333333`.


### Card 1 — EIXO 1 | cor `#7D1237` | x=1.27 cm, y=5.50 cm, 8,85 × 5,55 cm
- **Título exato:** `1. DADOS CADASTRAIS E COMUNICAÇÃO`
- **Subtópicos exatos:** `Homologar nome social`; `Atualizar dados`; `Emitir documentos`; `Fórum`; `Atendimento ao aluno`

### Card 2 — EIXO 2 | cor `#12A5A6` | x=10.88 cm, y=5.50 cm, 8,85 × 5,55 cm
- **Título exato:** `2. REGULARIZAÇÃO ACADÊMICA`
- **Subtópicos exatos:** `Gestão de documentos (colação de grau)`; `Aproveitamento de estudos`; `Plano de estudos`; `Regime de exercícios domiciliares`

### Card 3 — EIXO 3 | cor `#D9A441` | x=1.27 cm, y=11.60 cm, 8,85 × 5,55 cm
- **Título exato:** `3. TURMAS`
- **Subtópicos exatos:** `Estrutura curricular`; `Cadastrar programa do componente`; `Criar turma sem solicitação`; `Solicitar turma`; `Gerenciar turma`; `Consultar turmas`; `Alterar/Remover turma`

### Card 4 — EIXO 4 | cor `#2E7D59` | x=10.88 cm, y=11.60 cm, 8,85 × 5,55 cm
- **Título exato:** `4. MATRÍCULAS`
- **Subtópicos exatos:** `Matricular aluno`; `Extrapolar créditos mínimo e máximo`; `Alterar situação de matrícula`; `Consultar planos de matrícula`; `Transferir alunos entre turmas`; `Disciplina isolada`

### Card 5 — EIXO 5 | cor `#B33A4B` | x=1.27 cm, y=17.70 cm, 8,85 × 5,55 cm
- **Título exato:** `5. ATIVIDADES`
- **Subtópicos exatos:** `Orientação`; `Matricular`; `Alterar`; `Excluir`; `Consolidar`; `Cadastrar banca de TCC`; `Registro do ENADE`

### Card 6 — EIXO 6 | cor `#6B6B6B` | x=10.88 cm, y=17.70 cm, 8,85 × 5,55 cm
- **Título exato:** `6. CONSULTAS`
- **Subtópicos exatos:** `Consulta avançada`; `Situação da carteira de meia passagem`; `Atendimento socioeducacional`; `Calendário acadêmico`; `Relatórios`

- **Caixa APRESENTAÇÃO:** x=1,27 cm, y=24,00 cm, 18,46 cm × 3,00 cm; fundo `#FFF9EE`, borda `#E2DACD`, barra vertical esquerda 0,30 cm `#7D1237`; título `APRESENTAÇÃO` Arial Bold 10 pt `#7D1237`; texto Arial 11 pt `#333333`:
  > Este guia apresenta orientações objetivas para facilitar a execução dos principais procedimentos acadêmicos no SIGAA, contribuindo para a eficiência e a organização das rotinas de gestão acadêmica.
- **Tela do SIGAA:** não se aplica ao Template C (a base é ocupada pela caixa de Apresentação, 18,46 cm × 3,00 cm).

## PÁGINA 04 — Template E (FLUXOGRAMA / CARDS CONCEITUAIS)

- **Template:** E. **Cor exata do eixo temático:** `#12A5A6` — REGULARIZAÇÃO ACADÊMICA. Cabeçalho e rodapé fixos; numeração `04`.
- **Breadcrumb exato:** `REGULARIZAÇÃO ACADÊMICA` (Arial Bold 10 pt, CAIXA ALTA, `#12A5A6`), x=1,27 cm, y=2,06 cm.
- **Título exato:** `Etapas do Plano de Estudos` — Arial Bold 24 pt, `#191919`, x=1,27 cm, y=2,95 cm.
- **4 cards horizontais sequenciais** (brancos, borda `#DDD8CF`, filete lateral esquerdo 0,20 cm `#12A5A6`), cada um com 3,94 cm × 2,62 cm, y=5,50 cm, x=1,27 / 6,11 / 10,95 / 15,79 cm, separados por `>` em Arial Bold 14 pt `#D9A441` (x=5,21 / 10,05 / 14,89 cm):

  1. **SOLICITAR** — texto exato: `Novo plano, se o aluno não solicitar.`
  2. **ANALISAR** — texto exato: `Alterar, deferir ou indeferir o plano.`
  3. **HOMOLOGAR PAGAMENTO / ISENÇÃO** — texto exato: `Comprovante anexado após o deferimento.`
  4. **EXECUTAR** — texto exato: `Retorno ao status ATIVO e início da execução.`
- **Área de fluxograma:** x=1,27 cm, y=9,60 cm, largura total 18,09 cm, altura 16,80 cm; rótulo `FLUXO DA ANÁLISE — PLANO DE ESTUDOS`; 4 etapas de 17,40 cm × 2,60 cm:

  - `01` **SOLICITAR** — texto exato: `O(a) discente em cancelamento temporário solicita o plano de estudos no SIGAA. Quando não conseguir, a Coordenação pode criar um novo plano.`
  - `02` **ANALISAR** — texto exato: `A Coordenação analisa a proposta cadastrada, pode alterá-la e, ao final, defere ou indefere o plano.`
  - `03` **HOMOLOGAR PAGAMENTO / ISENÇÃO** — texto exato: `Após o deferimento, o(a) discente anexa o comprovante de pagamento ou de isenção para homologação.`
  - `04` **EXECUTAR** — texto exato: `O(a) discente retorna ao status ATIVO e deve iniciar a execução do plano.`
- **Caixa OBSERVAÇÃO** (filete `#12A5A6`, fundo `#FFF9EE`), 17,40 cm × 3,10 cm: `O Fluxo acima refere-se à adesão ao plano de estudos pelo SIGAA. Quando o(a) discente tiver solicitado o plano de estudos em período anterior à implantação dessa funcionalidade no SIGAA (período letivo 2023.1), a coordenação deverá realizar o Registro de Plano de Estudos Antigo (ver funcionalidade correspondente).`
- **Caminho / Passos 1–4 / Tela do SIGAA:** não se aplicam ao Template E; a área de 18,09 cm é integralmente dedicada ao fluxograma visual.

## PÁGINA 05 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `coluna`. Cabeçalho e rodapé fixos; numeração `05`.
- **Cor exata do eixo temático:** `#7D1237` — DADOS CADASTRAIS E COMUNICAÇÃO.
- **Breadcrumb exato:** `DADOS CADASTRAIS E COMUNICAÇÃO` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#7D1237`.
- **Título exato:** `Homologar nome social` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.32 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Aluno → Homologar Nome Social`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Escolha o status** — `Selecione Cadastrado no filtro de situação.`
  2. **Execute a busca** — `Clique em Buscar e visualize os resultados.`
  3. **Selecione o(a) discente** — `Abra o registro para atendimento.`
  4. **Analise a solicitação** — `Homologar ou indeferir a solicitação.`
  - Posições: x=1,27 cm, largura=7,00 cm; y=8,10 / 9,65 / 11,20 / 12,75 cm; altura=1,50 cm.

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **REGULAMENTAÇÃO** — filete `#12A5A6`, x=11.93 cm, y=8.10 cm, 7.50 cm × 5.60 cm; texto exato: `Resolução N° 242 CONSUN, de 10 de setembro de 2015. O nome social é aquele adotado pela pessoa conforme sua identidade de gênero.`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=11.30 cm.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

## PÁGINA 06 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `grade`. Cabeçalho e rodapé fixos; numeração `06`.
- **Cor exata do eixo temático:** `#7D1237` — DADOS CADASTRAIS E COMUNICAÇÃO.
- **Breadcrumb exato:** `DADOS CADASTRAIS E COMUNICAÇÃO` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#7D1237`.
- **Título exato:** `Atualizar dados pessoais` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.85 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Aluno → Atualizar dados pessoais`
  - `Aluno → Atualizar dados pessoais de Ingressantes`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Escolha o filtro** — `Matrícula, CPF, nome.`
  2. **Execute a busca** — `Visualize o resultado da busca.`
  3. **Selecione o(a) discente** — `Selecione o(a) discente para atendimento.`
  4. **Atualize o dado cadastral** — `Conforme apresentado no documento oficial apresentado pelo(a) discente.`
  - Posições: colunas x=1,27 e 10,83 cm (8,85 cm); linhas y=8,10 e 10,55 cm (2,25 cm).

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **OBSERVAÇÃO** — filete `#D9A441`, x=1.27 cm, y=13.20 cm, 18.46 cm × 1.60 cm; texto exato: `A alteração de dados não editáveis (nome do discente e CPF) deve ser solicitada à DIOAC.`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=11.30 cm.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

## PÁGINA 07 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `coluna`. Cabeçalho e rodapé fixos; numeração `07`.
- **Cor exata do eixo temático:** `#12A5A6` — REGULARIZAÇÃO ACADÊMICA.
- **Breadcrumb exato:** `REGULARIZAÇÃO ACADÊMICA` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#12A5A6`.
- **Título exato:** `Aproveitamento de estudos` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.85 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Aluno → Aproveitamento de Estudos → Gerenciar Solicitações de Aproveitamento`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Escolha o filtro** — `Matrícula, CPF, nome, tipo, situação e período.`
  2. **Execute a busca** — `Clique em Buscar e selecione o discente.`
  3. **Analise a solicitação** — `Encaminhe ao parecerista ou à subunidade.`
  4. **Homologue a solicitação** — `DEFERIDA ou INDEFERIDA: Homologar Solicitação.`
  - Posições: x=1,27 cm, largura=7,00 cm; y=8,10 / 9,65 / 11,20 / 12,75 cm; altura=1,50 cm.

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **OBSERVAÇÃO** — filete `#12A5A6`, x=11.93 cm, y=8.10 cm, 7.50 cm × 5.60 cm; texto exato: `O aproveitamento abrange componentes curriculares realizados em instituições de ensino superior, nacionais ou estrangeiras, em cursos de graduação ou pós-graduação stricto sensu, bem como em cursos de educação profissional técnica de nível médio (RESOLUÇÃO nº 4.294/2026-CONSEPE).`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=11.30 cm.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

## PÁGINA 08 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `coluna`. Cabeçalho e rodapé fixos; numeração `08`.
- **Cor exata do eixo temático:** `#12A5A6` — REGULARIZAÇÃO ACADÊMICA.
- **Breadcrumb exato:** `REGULARIZAÇÃO ACADÊMICA` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#12A5A6`.
- **Título exato:** `Analisar plano de estudos do discente` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.32 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Aluno → Plano de Estudos → Gerenciar Plano de Estudos Solicitados`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Escolha o filtro** — `Matrícula, nome e status (análise coordenação).`
  2. **Execute a busca** — `Clique em Buscar Planos e veja o resultado.`
  3. **Selecione o(a) discente** — `Abra a proposta cadastrada pelo(a) discente.`
  4. **Analise e confirme** — `Revise as inclusões, aceite ou não e confirme.`
  - Posições: x=1,27 cm, largura=7,00 cm; y=8,10 / 9,65 / 11,20 / 12,75 cm; altura=1,50 cm.

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **REGRA CRÍTICA** — filete `#D9A441`, x=11.93 cm, y=8.10 cm, 7.50 cm × 5.60 cm; texto exato: `Ao selecionar NÃO para a opção Aceitar plano de estudos, o(a) discente será automaticamente DESLIGADO. Caso deseje corrigir o plano, consulte Alteração/prorrogação do plano de estudos.`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=11.30 cm.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

## PÁGINA 09 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `coluna`. Cabeçalho e rodapé fixos; numeração `09`.
- **Cor exata do eixo temático:** `#D9A441` — TURMAS.
- **Breadcrumb exato:** `TURMAS` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#D9A441`.
- **Título exato:** `Solicitar turma` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.85 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Turmas → Solicitar Abertura de Turmas Regulares → Nova Solicitação`
  - `Turmas → Solicitar Abertura de Turmas de Férias → Solicitar turma de férias`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Consulte a estrutura** — `Consultas → Estruturas Curriculares.`
  2. **Abra Nova Solicitação** — `Turmas → Solicitar Abertura de Turmas Regulares.`
  3. **Localize o componente** — `Busque pelo código da estrutura atual.`
  4. **Defina reservas e horários** — `Ingressantes + veteranos + plano de estudos.`
  - Posições: x=1,27 cm, largura=7,00 cm; y=8,10 / 9,65 / 11,20 / 12,75 cm; altura=1,50 cm.

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **REGRA CRÍTICA** — filete `#12A5A6`, x=11.93 cm, y=8.10 cm, 7.50 cm × 2.60 cm; texto exato: `O total de vagas ofertadas deve ser igual à soma das reservas preenchidas.`
  - **OBSERVAÇÃO** — filete `#D9A441`, x=11.93 cm, y=11.00 cm, 7.50 cm × 3.00 cm; texto exato: `Para reaproveitar uma solicitação anterior, use Repetir Solicitação no mesmo submenu. Respeite o período de solicitação de turmas do calendário.`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=11.30 cm.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

## PÁGINA 10 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `coluna`. Cabeçalho e rodapé fixos; numeração `10`.
- **Cor exata do eixo temático:** `#2E7D59` — MATRÍCULAS.
- **Breadcrumb exato:** `MATRÍCULAS` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#2E7D59`.
- **Título exato:** `Matricular aluno ativo` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.32 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Matrículas → Matricular Aluno Ativo`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Localize o(a) discente** — `Matrícula, CPF, Nome do Discente.`
  2. **Selecione as turmas** — `Turmas abertas no período vigente.`
  3. **Confirme a matrícula** — `Revise antes de confirmar.`
  4. **Observe o prazo** — `Período de ajuste, conforme calendário acadêmico.`
  - Posições: x=1,27 cm, largura=7,00 cm; y=8,10 / 9,65 / 11,20 / 12,75 cm; altura=1,50 cm.

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **ATENÇÃO** — filete `#D9A441`, x=11.93 cm, y=8.10 cm, 7.50 cm × 2.60 cm; texto exato: `Essa operação poderá ser realizada no período de ajuste de componentes curriculares, conforme calendário acadêmico.`
  - **OBSERVAÇÃO** — filete `#12A5A6`, x=11.93 cm, y=11.00 cm, 7.50 cm × 3.00 cm; texto exato: `A opção Matricular Aluno em Turma de Férias possibilita a inscrição de discentes em componentes do período especial.`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=11.30 cm.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

## PÁGINA 11 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `coluna`. Cabeçalho e rodapé fixos; numeração `11`.
- **Cor exata do eixo temático:** `#B33A4B` — ATIVIDADES.
- **Breadcrumb exato:** `ATIVIDADES` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#B33A4B`.
- **Título exato:** `Gestão de atividades` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.85 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Atividade → Solicitações`
  - `Atividade → Gerenciar Solicitações de Consolidação de Atividade Complementar`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Escolha o filtro** — `Atividade, Status e Período.`
  2. **Execute a busca** — `Selecione o(a) discente.`
  3. **Analise a solicitação** — `Negar ou Atender: informe ano-período e docente.`
  4. **Consolide a atividade** — `Aprovar com análise e média ou negar com justificativa.`
  - Posições: x=1,27 cm, largura=7,00 cm; y=8,10 / 9,65 / 11,20 / 12,75 cm; altura=1,50 cm.

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **OBSERVAÇÃO** — filete `#12A5A6`, x=11.93 cm, y=8.10 cm, 7.50 cm × 2.60 cm; texto exato: `Ao atender a solicitação, selecione Preencher em Lote (informações replicadas para todos os discentes) ou Preencher Individualmente.`
  - **ATENÇÃO** — filete `#D9A441`, x=11.93 cm, y=11.00 cm, 7.50 cm × 3.00 cm; texto exato: `Para NEGAR a solicitação, insira a JUSTIFICATIVA. Para APROVAR, preencha o campo de ANÁLISE e média, quando disponível.`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=11.30 cm.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

## PÁGINA 12 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `coluna`. Cabeçalho e rodapé fixos; numeração `12`.
- **Cor exata do eixo temático:** `#6B6B6B` — CONSULTAS.
- **Breadcrumb exato:** `CONSULTAS` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#6B6B6B`.
- **Título exato:** `Consulta avançada` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.32 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Aluno → Consulta Avançada`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Escolha os filtros** — `Conforme o objetivo da consulta.`
  2. **Execute a busca** — `Selecione a opção Buscar.`
  3. **Visualize o resultado** — `Confira os registros retornados.`
  4. **Exporte, se necessário** — `Relatório em CSV ou planilha do Excel.`
  - Posições: x=1,27 cm, largura=7,00 cm; y=8,10 / 9,65 / 11,20 / 12,75 cm; altura=1,50 cm.

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **OBSERVAÇÃO** — filete `#12A5A6`, x=11.93 cm, y=8.10 cm, 7.50 cm × 2.60 cm; texto exato: `É possível ainda gerar um relatório em formato CSV ou planilha do Excel.`
  - **ATENÇÃO** — filete `#D9A441`, x=11.93 cm, y=11.00 cm, 7.50 cm × 3.00 cm; texto exato: `O menu Relatórios reúne listas de discentes, turmas e componentes curriculares, matrículas e trancamentos, e docentes (Eixo 6).`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=11.30 cm.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

## PÁGINA 13 — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `grade`. Cabeçalho e rodapé fixos; numeração `13`.
- **Cor exata do eixo temático:** `#7D1237` — DADOS CADASTRAIS E COMUNICAÇÃO.
- **Breadcrumb exato:** `DADOS CADASTRAIS E COMUNICAÇÃO` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `#7D1237`.
- **Título exato:** `Fórum e atendimento ao aluno` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × 1.85 cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:

  - `Aluno → Fórum de cursos  |  Página inicial SIGAA → Fórum de cursos`
  - `Página inicial SIGAA → Atendimento ao aluno`
- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):

  1. **Cadastre novo tópico** — `Título, conteúdo e arquivo (anexo).`
  2. **Notifique os discentes** — `Selecione Enviar e-mail para todos os alunos?`
  3. **Solicitações não respondidas** — `Visualize as novas solicitações dos(as) discentes.`
  4. **Solicitações respondidas** — `Visualize as respostas já enviadas pela Coordenação.`
  - Posições: colunas x=1,27 e 10,83 cm (8,85 cm); linhas y=8,10 e 10,55 cm (2,25 cm).

- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):
  - **ATENÇÃO** — filete `#12A5A6`, x=1.27 cm, y=25.10 cm, 18.46 cm × 2.00 cm; texto exato: `As solicitações não respondidas e as respostas já enviadas pela Coordenação são visualizadas em Página inicial SIGAA → Atendimento ao aluno.`

- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y=15.20 cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**

  - Imagem 1: x=1.27 cm, y=15.70 cm, largura=18.08 cm, altura=4.30 cm; rótulo da etapa `ETAPA 1 — FÓRUM DE CURSOS`.
  - Imagem 2: x=1.27 cm, y=20.35 cm, largura=18.08 cm, altura=4.30 cm; rótulo da etapa `ETAPA 2 — ATENDIMENTO AO ALUNO`.
- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y=27.60 cm, Arial Regular 10,5 pt, `#6B6B6B`.

---

## Observações de produção (divergências declaradas, não alterações de grid)

1. As capturas de tela do SIGAA do guia do discente (36 imagens extraídas do PDF de referência) mostram telas do **Portal do Discente**. Como este guia é do **Portal da Coordenação**, nenhuma foi reaproveitada: cada página D traz o espaço reservado com as dimensões exatas, pronto para receber a captura correta, e a legenda `Fonte: SIGAA, 2026`.
2. O selo e o logo da capa usam os **arquivos nativos oficiais** `logo60-capa.png` e `logo60-selo.png` da pasta `assets/` do modelo no Google Drive (1718 × 1494 px, RGBA com fundo transparente). A proporção de 1,15 é exatamente a das caixas de 9,89 × 8,60 cm e 1,85 × 1,61 cm, portanto não há recorte, distorção ou sobra. A versão anterior (marca de 380 × 232 px embutida em `assistente-dioac/`) foi substituída por esses originais.
3. No PDF gerado por Chromium em Linux, `Arial` é substituído por `Liberation Sans` (metrica compatível) e `Lucida Handwriting` por itálico da mesma família. No navegador do usuário, com as fontes instaladas, a composição usa as fontes originais.
4. Textos, caminhos no SIGAA e normas citadas vêm do **Manual do Coordenador SIGAA 2026 (PROEN/UFMA)** presente na base do Assistente DIOAC e do **Guia SIGAA — Discente de Graduação** (equipe técnica). Nenhum procedimento, prazo ou norma foi inventado.
