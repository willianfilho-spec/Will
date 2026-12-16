# -*- coding: utf-8 -*-
"""
Gerador do GUIA SIGAA — COORDENAÇÃO DE CURSO (DIOAC | PROEN | UFMA | 2026).

Fonte única de verdade: as estruturas EIXOS / PAGINAS abaixo. A partir delas
este script produz:
  - Guia_SIGAA_Coordenacao.html  (A4 vertical, posicionamento absoluto em cm)
  - ESPECIFICACAO_EDITORIAL.md   (memorial descritivo, página por página)

O PDF é gerado a partir do HTML com Chromium headless (ver gerar_pdf.mjs).
Nenhuma medida, cor, fonte ou texto é decidida em outro lugar.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# 1. PALETA CANÔNICA (REGRAS INVIOLÁVEIS)
# ---------------------------------------------------------------------------
C = {
    "capa": "#5E0C2A",          # fundo da capa e barra do rodapé
    "vinho": "#7D1237",         # Eixo 1, badges, títulos de caixas, caminhos
    "dourado": "#D9A441",        # Eixo 3, faixa 1, numeração, ">"
    "teal": "#12A5A6",           # Eixo 2, faixa 3, filetes
    "verde": "#2E7D59",          # Eixo 4
    "vermelho": "#B33A4B",       # Eixo 5
    "cinza": "#6B6B6B",          # Eixo 6, rótulos, legendas
    "papel": "#FCFBF8",          # fundo das páginas internas
    "areia": "#F2EEE6",          # caixa CAMINHO NO SIGAA
    "creme": "#FFF9EE",          # caixas de destaque / APRESENTAÇÃO
    "borda": "#E2DACD",          # bordas de cards e caixas
    "tinta": "#191919",          # títulos
    "corpo": "#333333",          # texto corrido
    "branco": "#FFFFFF",
}

EIXOS = [
    {
        "n": 1, "nome": "DADOS CADASTRAIS E COMUNICAÇÃO", "cor": C["vinho"],
        "topicos": ["Homologar nome social", "Atualizar dados", "Emitir documentos",
                    "Fórum", "Atendimento ao aluno"],
    },
    {
        "n": 2, "nome": "REGULARIZAÇÃO ACADÊMICA", "cor": C["teal"],
        "topicos": ["Gestão de documentos (colação de grau)", "Aproveitamento de estudos",
                    "Plano de estudos", "Regime de exercícios domiciliares"],
    },
    {
        "n": 3, "nome": "TURMAS", "cor": C["dourado"],
        "topicos": ["Estrutura curricular", "Cadastrar programa do componente",
                    "Criar turma sem solicitação", "Solicitar turma", "Gerenciar turma",
                    "Consultar turmas", "Alterar/Remover turma"],
    },
    {
        "n": 4, "nome": "MATRÍCULAS", "cor": C["verde"],
        "topicos": ["Matricular aluno", "Extrapolar créditos mínimo e máximo",
                    "Alterar situação de matrícula", "Consultar planos de matrícula",
                    "Transferir alunos entre turmas", "Disciplina isolada"],
    },
    {
        "n": 5, "nome": "ATIVIDADES", "cor": C["vermelho"],
        "topicos": ["Orientação", "Matricular", "Alterar", "Excluir", "Consolidar",
                    "Cadastrar banca de TCC", "Registro do ENADE"],
    },
    {
        "n": 6, "nome": "CONSULTAS", "cor": C["cinza"],
        "topicos": ["Consulta avançada", "Situação da carteira de meia passagem",
                    "Atendimento socioeducacional", "Calendário acadêmico", "Relatórios"],
    },
]

# ---------------------------------------------------------------------------
# 2. CONTEÚDO DO EXPEDIENTE (nomes públicos do Guia SIGAA — Discente, DIOAC/PROEN)
# ---------------------------------------------------------------------------
AUTORIDADES = [
    ("FERNANDO CARVALHO SILVA", "Reitor"),
    ("LEONARDO SILVA SOARES", "Vice-Reitor"),
    ("ROMILDO MARTINS SAMPAIO", "Pró-Reitor de Ensino"),
    ("KÁTIA SIMONE TEIXEIRA DA SILVA DE LA SALLES", "Diretora de Organização Acadêmica - DIOAC"),
]
EQUIPE_DIOAC = [
    "ALESSANDRA KARLA OLIVEIRA AMORIM MUNIZ", "ANA PAULA DE ALBUQUERQUE MARTINS",
    "FRANCISCO DAS CHAGAS DE MESQUITA COSTA", "IZABELLA DOS SANTOS JANSEN FERREIRA DE OLIVEIRA",
    "JORGE HENRIQUE MARIANO CAVALCANTE", "JOSÉ RIBAMAR ARANHA FILHO",
    "KEILA CRISTINA RIBEIRO VALE", "KELLEN REGINA MORAES COIMBRA",
    "MIREYA SUSI RIBEIRO FERNANDES", "ROBERTA LILLYAN RODRIGUES REIS",
    "WILLIAN BARBOSA FILHO",
]
APRESENTACAO = (
    "Este guia apresenta orientações objetivas para facilitar a execução dos principais "
    "procedimentos acadêmicos no SIGAA, contribuindo para a eficiência e a organização das "
    "rotinas de gestão acadêmica."
)

# ---------------------------------------------------------------------------
# 3. PÁGINAS DE PROCEDIMENTO (TEMPLATE D)
#    Textos extraídos do Manual do Coordenador SIGAA 2026 (PROEN/UFMA).
# ---------------------------------------------------------------------------
def D(**kw):
    kw["template"] = "D"
    kw.setdefault("caminho_altura", 1.32)
    kw.setdefault("layout", "coluna")
    kw.setdefault("caixas", [])
    kw.setdefault("label_tela_y", 15.20)
    kw.setdefault("legenda_y", 27.60)
    return kw

PAGINAS_D = [
    D(
        numero="05", eixo=1,
        titulo="Homologar nome social",
        caminho=["Aluno → Homologar Nome Social"],
        passos=[
            ("Escolha o status", "Selecione Cadastrado no filtro de situação."),
            ("Execute a busca", "Clique em Buscar e visualize os resultados."),
            ("Selecione o(a) discente", "Abra o registro para atendimento."),
            ("Analise a solicitação", "Homologar ou indeferir a solicitação."),
        ],
        caixas=[{
            "titulo": "REGULAMENTAÇÃO", "filete": C["teal"],
            "texto": "Resolução N° 242 CONSUN, de 10 de setembro de 2015. "
                     "O nome social é aquele adotado pela pessoa conforme sua identidade de gênero.",
            "x": 11.93, "y": 8.10, "w": 7.50, "h": 5.60,
        }],
        telas=[{"x": 1.27, "y": 15.70, "w": 18.08, "h": 11.30}],
    ),
    D(
        numero="06", eixo=1,
        titulo="Atualizar dados pessoais",
        caminho=["Aluno → Atualizar dados pessoais",
                 "Aluno → Atualizar dados pessoais de Ingressantes"],
        caminho_altura=1.85, layout="grade",
        passos=[
            ("Escolha o filtro", "Matrícula, CPF, nome."),
            ("Execute a busca", "Visualize o resultado da busca."),
            ("Selecione o(a) discente", "Selecione o(a) discente para atendimento."),
            ("Atualize o dado cadastral", "Conforme apresentado no documento oficial apresentado pelo(a) discente."),
        ],
        caixas=[{
            "titulo": "OBSERVAÇÃO", "filete": C["dourado"],
            "texto": "A alteração de dados não editáveis (nome do discente e CPF) deve ser solicitada à DIOAC.",
            "x": 1.27, "y": 13.20, "w": 18.46, "h": 1.60,
        }],
        telas=[{"x": 1.27, "y": 15.70, "w": 18.08, "h": 11.30}],
    ),
    D(
        numero="07", eixo=2,
        titulo="Aproveitamento de estudos",
        caminho=["Aluno → Aproveitamento de Estudos → Gerenciar Solicitações de Aproveitamento"],
        caminho_altura=1.85,
        passos=[
            ("Escolha o filtro", "Matrícula, CPF, nome, tipo, situação e período."),
            ("Execute a busca", "Clique em Buscar e selecione o discente."),
            ("Analise a solicitação", "Encaminhe ao parecerista ou à subunidade."),
            ("Homologue a solicitação", "DEFERIDA ou INDEFERIDA: Homologar Solicitação."),
        ],
        caixas=[{
            "titulo": "OBSERVAÇÃO", "filete": C["teal"],
            "texto": "O aproveitamento abrange componentes curriculares realizados em instituições "
                     "de ensino superior, nacionais ou estrangeiras, em cursos de graduação ou "
                     "pós-graduação stricto sensu, bem como em cursos de educação profissional "
                     "técnica de nível médio (RESOLUÇÃO nº 4.294/2026-CONSEPE).",
            "x": 11.93, "y": 8.10, "w": 7.50, "h": 5.60,
        }],
        telas=[{"x": 1.27, "y": 15.70, "w": 18.08, "h": 11.30}],
    ),
    D(
        numero="08", eixo=2,
        titulo="Analisar plano de estudos do discente",
        caminho=["Aluno → Plano de Estudos → Gerenciar Plano de Estudos Solicitados"],
        passos=[
            ("Escolha o filtro", "Matrícula, nome e status (análise coordenação)."),
            ("Execute a busca", "Clique em Buscar Planos e veja o resultado."),
            ("Selecione o(a) discente", "Abra a proposta cadastrada pelo(a) discente."),
            ("Analise e confirme", "Revise as inclusões, aceite ou não e confirme."),
        ],
        caixas=[{
            "titulo": "REGRA CRÍTICA", "filete": C["dourado"],
            "texto": "Ao selecionar NÃO para a opção Aceitar plano de estudos, o(a) discente será "
                     "automaticamente DESLIGADO. Caso deseje corrigir o plano, consulte "
                     "Alteração/prorrogação do plano de estudos.",
            "x": 11.93, "y": 8.10, "w": 7.50, "h": 5.60,
        }],
        telas=[{"x": 1.27, "y": 15.70, "w": 18.08, "h": 11.30}],
    ),
    D(
        numero="09", eixo=3,
        titulo="Solicitar turma",
        caminho=["Turmas → Solicitar Abertura de Turmas Regulares → Nova Solicitação",
                 "Turmas → Solicitar Abertura de Turmas de Férias → Solicitar turma de férias"],
        caminho_altura=1.85,
        passos=[
            ("Consulte a estrutura", "Consultas → Estruturas Curriculares."),
            ("Abra Nova Solicitação", "Turmas → Solicitar Abertura de Turmas Regulares."),
            ("Localize o componente", "Busque pelo código da estrutura atual."),
            ("Defina reservas e horários", "Ingressantes + veteranos + plano de estudos."),
        ],
        caixas=[{
            "titulo": "REGRA CRÍTICA", "filete": C["teal"],
            "texto": "O total de vagas ofertadas deve ser igual à soma das reservas preenchidas.",
            "x": 11.93, "y": 8.10, "w": 7.50, "h": 2.60,
        }, {
            "titulo": "OBSERVAÇÃO", "filete": C["dourado"],
            "texto": "Para reaproveitar uma solicitação anterior, use Repetir Solicitação no mesmo "
                     "submenu. Respeite o período de solicitação de turmas do calendário.",
            "x": 11.93, "y": 11.00, "w": 7.50, "h": 3.00,
        }],
        telas=[{"x": 1.27, "y": 15.70, "w": 18.08, "h": 11.30}],
    ),
    D(
        numero="10", eixo=4,
        titulo="Matricular aluno ativo",
        caminho=["Matrículas → Matricular Aluno Ativo"],
        passos=[
            ("Localize o(a) discente", "Matrícula, CPF, Nome do Discente."),
            ("Selecione as turmas", "Turmas abertas no período vigente."),
            ("Confirme a matrícula", "Revise antes de confirmar."),
            ("Observe o prazo", "Período de ajuste, conforme calendário acadêmico."),
        ],
        caixas=[{
            "titulo": "ATENÇÃO", "filete": C["dourado"],
            "texto": "Essa operação poderá ser realizada no período de ajuste de componentes "
                     "curriculares, conforme calendário acadêmico.",
            "x": 11.93, "y": 8.10, "w": 7.50, "h": 2.60,
        }, {
            "titulo": "OBSERVAÇÃO", "filete": C["teal"],
            "texto": "A opção Matricular Aluno em Turma de Férias possibilita a inscrição de "
                     "discentes em componentes do período especial.",
            "x": 11.93, "y": 11.00, "w": 7.50, "h": 3.00,
        }],
        telas=[{"x": 1.27, "y": 15.70, "w": 18.08, "h": 11.30}],
    ),
    D(
        numero="11", eixo=5,
        titulo="Gestão de atividades",
        caminho=["Atividade → Solicitações",
                 "Atividade → Gerenciar Solicitações de Consolidação de Atividade Complementar"],
        caminho_altura=1.85,
        passos=[
            ("Escolha o filtro", "Atividade, Status e Período."),
            ("Execute a busca", "Selecione o(a) discente."),
            ("Analise a solicitação", "Negar ou Atender: informe ano-período e docente."),
            ("Consolide a atividade", "Aprovar com análise e média ou negar com justificativa."),
        ],
        caixas=[{
            "titulo": "OBSERVAÇÃO", "filete": C["teal"],
            "texto": "Ao atender a solicitação, selecione Preencher em Lote (informações replicadas "
                     "para todos os discentes) ou Preencher Individualmente.",
            "x": 11.93, "y": 8.10, "w": 7.50, "h": 2.60,
        }, {
            "titulo": "ATENÇÃO", "filete": C["dourado"],
            "texto": "Para NEGAR a solicitação, insira a JUSTIFICATIVA. Para APROVAR, preencha o "
                     "campo de ANÁLISE e média, quando disponível.",
            "x": 11.93, "y": 11.00, "w": 7.50, "h": 3.00,
        }],
        telas=[{"x": 1.27, "y": 15.70, "w": 18.08, "h": 11.30}],
    ),
    D(
        numero="12", eixo=6,
        titulo="Consulta avançada",
        caminho=["Aluno → Consulta Avançada"],
        passos=[
            ("Escolha os filtros", "Conforme o objetivo da consulta."),
            ("Execute a busca", "Selecione a opção Buscar."),
            ("Visualize o resultado", "Confira os registros retornados."),
            ("Exporte, se necessário", "Relatório em CSV ou planilha do Excel."),
        ],
        caixas=[{
            "titulo": "OBSERVAÇÃO", "filete": C["teal"],
            "texto": "É possível ainda gerar um relatório em formato CSV ou planilha do Excel.",
            "x": 11.93, "y": 8.10, "w": 7.50, "h": 2.60,
        }, {
            "titulo": "ATENÇÃO", "filete": C["dourado"],
            "texto": "O menu Relatórios reúne listas de discentes, turmas e componentes curriculares, "
                     "matrículas e trancamentos, e docentes (Eixo 6).",
            "x": 11.93, "y": 11.00, "w": 7.50, "h": 3.00,
        }],
        telas=[{"x": 1.27, "y": 15.70, "w": 18.08, "h": 11.30}],
    ),
    D(
        numero="13", eixo=1,
        titulo="Fórum e atendimento ao aluno",
        caminho=["Aluno → Fórum de cursos  |  Página inicial SIGAA → Fórum de cursos",
                 "Página inicial SIGAA → Atendimento ao aluno"],
        caminho_altura=1.85, layout="grade",
        passos=[
            ("Cadastre novo tópico", "Título, conteúdo e arquivo (anexo)."),
            ("Notifique os discentes", "Selecione Enviar e-mail para todos os alunos?"),
            ("Solicitações não respondidas", "Visualize as novas solicitações dos(as) discentes."),
            ("Solicitações respondidas", "Visualize as respostas já enviadas pela Coordenação."),
        ],
        caixas=[{
            "titulo": "ATENÇÃO", "filete": C["teal"],
            "texto": "As solicitações não respondidas e as respostas já enviadas pela Coordenação "
                     "são visualizadas em Página inicial SIGAA → Atendimento ao aluno.",
            "x": 1.27, "y": 25.10, "w": 18.46, "h": 2.00,
        }],
        telas=[
            {"x": 1.27, "y": 15.70, "w": 18.08, "h": 4.30,
             "rotulo": "ETAPA 1 — FÓRUM DE CURSOS"},
            {"x": 1.27, "y": 20.35, "w": 18.08, "h": 4.30,
             "rotulo": "ETAPA 2 — ATENDIMENTO AO ALUNO"},
        ],
    ),
]

# ---------------------------------------------------------------------------
# 4. PÁGINA DE FLUXO / CARDS CONCEITUAIS (TEMPLATE E)
# ---------------------------------------------------------------------------
PAGINA_E = {
    "template": "E", "numero": "04", "eixo": 2,
    "titulo": "Etapas do Plano de Estudos",
    "cards": [
        ("SOLICITAR", "Novo plano, se o aluno não solicitar."),
        ("ANALISAR", "Alterar, deferir ou indeferir o plano."),
        ("HOMOLOGAR PAGAMENTO / ISENÇÃO", "Comprovante anexado após o deferimento."),
        ("EXECUTAR", "Retorno ao status ATIVO e início da execução."),
    ],
    "fluxo": [
        ("01", "SOLICITAR", "O(a) discente em cancelamento temporário solicita o plano de estudos no SIGAA. "
                            "Quando não conseguir, a Coordenação pode criar um novo plano."),
        ("02", "ANALISAR", "A Coordenação analisa a proposta cadastrada, pode alterá-la e, ao final, "
                          "defere ou indefere o plano."),
        ("03", "HOMOLOGAR PAGAMENTO / ISENÇÃO", "Após o deferimento, o(a) discente anexa o comprovante de "
                                                 "pagamento ou de isenção para homologação."),
        ("04", "EXECUTAR", "O(a) discente retorna ao status ATIVO e deve iniciar a execução do plano."),
    ],
    "observacao": "O Fluxo acima refere-se à adesão ao plano de estudos pelo SIGAA. Quando o(a) "
                  "discente tiver solicitado o plano de estudos em período anterior à implantação "
                  "dessa funcionalidade no SIGAA (período letivo 2023.1), a coordenação deverá "
                  "realizar o Registro de Plano de Estudos Antigo (ver funcionalidade correspondente).",
}

# ---------------------------------------------------------------------------
# 5. CSS — TRAVAS DE GEOMETRIA (todas as posições em centímetros)
# ---------------------------------------------------------------------------
CSS = """
:root{
  --bordo-escuro:#5E0C2A; --vinho:#7D1237; --dourado:#D9A441; --teal:#12A5A6;
  --verde:#2E7D59; --vermelho:#B33A4B; --cinza:#6B6B6B;
  --papel:#FCFBF8; --areia:#F2EEE6; --creme:#FFF9EE; --borda:#E2DACD;
  --tinta:#191919; --corpo:#333333; --branco:#FFFFFF;
}
@page{ size:A4 portrait; margin:0; }
*{box-sizing:border-box;margin:0;padding:0;
  font-family:Arial,Helvetica,sans-serif;letter-spacing:normal;
  -webkit-print-color-adjust:exact!important;print-color-adjust:exact!important;}
body{background:#E5E5E5;}
.abs{position:absolute;}
.pagina{
  position:relative;width:21.00cm;height:29.70cm;overflow:hidden;
  background:var(--papel);margin:1cm auto;box-shadow:0 4px 16px rgba(0,0,0,.18);
  break-after:page;page-break-after:always;
}
.pagina.capa{background:var(--bordo-escuro);}
@media print{
  body{background:#FFFFFF;}
  .pagina{margin:0;box-shadow:none;}
  .pagina:last-of-type{break-after:auto;page-break-after:auto;}
}
/* --- Cabeçalho fixo (páginas internas) --- */
.faixa{position:absolute;left:0;}
.rotulo-guia{font-size:9pt;font-weight:700;color:var(--cinza);
  display:flex;align-items:center;}
.selo img{width:100%;height:100%;object-fit:contain;display:block;}
/* --- Rodapé fixo (páginas internas) --- */
.rodape{position:absolute;left:0;top:28.80cm;width:21.00cm;height:0.90cm;
  background:var(--bordo-escuro);display:flex;align-items:center;}
.rodape .unidade{margin-left:1.27cm;font-size:9pt;font-weight:700;color:var(--branco);}
.rodape .numero{margin-left:auto;margin-right:1.26cm;width:2.66cm;text-align:right;
  font-size:10.5pt;font-weight:700;color:var(--dourado);}
/* --- Capa (Template A) --- */
.logo60{display:flex;align-items:center;justify-content:center;}
.logo60 img{width:100%;height:100%;object-fit:contain;display:block;}
.capa-titulo{font-size:32pt;font-weight:700;color:var(--branco);line-height:1.08;
  text-align:center;text-transform:uppercase;display:flex;align-items:center;justify-content:center;}
.capa-tarja{background:var(--dourado);color:var(--vinho);font-size:14pt;font-weight:700;
  display:flex;align-items:center;justify-content:center;text-align:center;}
.capa-frase{font-family:'Lucida Handwriting','Segoe Script',cursive;font-size:18pt;
  color:#F4E7DF;text-align:center;display:flex;align-items:center;justify-content:center;}
.capa-assinatura{font-size:9pt;font-weight:700;color:var(--branco);text-align:center;
  display:flex;align-items:center;justify-content:center;}
/* --- Expediente (Template B) --- */
.expediente-titulo{font-size:18pt;font-weight:700;color:var(--tinta);text-align:center;
  display:flex;align-items:center;justify-content:center;}
.pessoa{text-align:center;}
.pessoa .nome{font-size:12pt;font-weight:700;color:var(--vinho);text-transform:uppercase;
  line-height:1.15;}
.pessoa .cargo{font-size:11pt;font-weight:400;color:var(--corpo);line-height:1.25;}
.equipe-rotulo{font-size:12pt;font-weight:700;color:var(--vinho);text-align:center;
  text-transform:uppercase;}
.equipe-linha{font-size:10.5pt;font-weight:700;color:var(--vinho);text-align:center;
  line-height:1.35;text-transform:uppercase;}
/* --- Sumário visual (Template C) --- */
.sumario-titulo{font-size:22pt;font-weight:700;color:var(--vinho);line-height:1.1;}
.card-sumario{background:var(--branco);border:0.02cm solid var(--borda);overflow:hidden;}
.card-sumario .tarja{height:0.32cm;}
.card-sumario .card-titulo{font-size:13pt;font-weight:700;line-height:1.1;}
.card-sumario ul{list-style:none;}
.card-sumario li{font-size:12pt;color:var(--corpo);line-height:1.18;}
.card-sumario li::before{content:"• ";color:inherit;}
.apresentacao{background:var(--creme);border:0.02cm solid var(--borda);}
.apresentacao .barra{position:absolute;left:0;top:0;bottom:0;width:0.30cm;background:var(--vinho);}
.apresentacao h3{font-size:10pt;font-weight:700;color:var(--vinho);margin-bottom:0.18cm;}
.apresentacao p{font-size:11pt;color:var(--corpo);line-height:1.3;}
/* --- Página padrão de procedimento (Template D) --- */
.migalha{font-size:10pt;font-weight:700;text-transform:uppercase;line-height:1.15;}
.titulo-func{font-size:24pt;font-weight:700;color:var(--tinta);line-height:1.05;
  display:flex;align-items:center;}
.caminho{background:var(--areia);}
.caminho .lb{position:absolute;left:0.58cm;font-size:9pt;font-weight:700;color:var(--cinza);}
.caminho .tr{position:absolute;left:4.28cm;width:13.90cm;font-size:10.5pt;font-weight:700;
  color:var(--vinho);line-height:1.35;}
.lb-bloco{font-size:9pt;font-weight:700;color:var(--cinza);}
.lb-tela{font-size:9pt;font-weight:700;color:var(--vinho);}
.passo{display:flex;gap:0.25cm;align-items:flex-start;}
.passo .badge{width:0.88cm;height:0.80cm;flex:none;background:var(--vinho);
  color:var(--branco);font-size:10.5pt;font-weight:700;
  display:flex;align-items:center;justify-content:center;}
.passo .txt{width:100%;}
.passo .st{font-size:10.5pt;font-weight:700;color:var(--tinta);line-height:1.15;
  display:block;margin-bottom:0.08cm;}
.passo .sd{font-size:10.5pt;font-weight:400;color:var(--cinza);line-height:1.18;}
.caixa{background:var(--creme);border:0.02cm solid var(--borda);}
.caixa .filete{position:absolute;left:0;top:0;bottom:0;width:0.22cm;}
.caixa .interno{padding:0.32cm 0.38cm 0.32cm 0.52cm;}
.caixa .ct{font-size:9.5pt;font-weight:700;color:var(--vinho);margin-bottom:0.16cm;
  text-transform:uppercase;}
.caixa .cx{font-size:10.5pt;color:var(--cinza);line-height:1.25;}
.reserva{background:var(--branco);border:0.02cm dashed var(--borda);
  display:flex;align-items:center;justify-content:center;text-align:center;
  font-size:10pt;color:var(--cinza);line-height:1.4;}
.legenda{font-size:10.5pt;color:var(--cinza);}
/* --- Fluxo / cards conceituais (Template E) --- */
.card-fluxo{background:var(--branco);border:0.02cm solid var(--borda);overflow:hidden;}
.card-fluxo .filete{position:absolute;left:0;top:0;bottom:0;width:0.20cm;}
.card-fluxo .n{font-size:8.5pt;font-weight:700;color:var(--dourado);line-height:1.1;}
.card-fluxo .tt{font-size:9.5pt;font-weight:700;color:var(--tinta);line-height:1.08;}
.card-fluxo .dd{font-size:8.5pt;color:var(--corpo);line-height:1.12;}
.separador{font-size:14pt;font-weight:700;color:var(--dourado);
  display:flex;align-items:center;justify-content:center;}
.fluxo-area{background:var(--branco);border:0.02cm solid var(--borda);}
.etapa-fluxo{background:var(--papel);border:0.02cm solid var(--borda);}
.etapa-fluxo .num{font-size:14pt;font-weight:700;color:var(--dourado);}
.etapa-fluxo .tt{font-size:11pt;font-weight:700;color:var(--vinho);}
.etapa-fluxo .dd{font-size:10.5pt;color:var(--corpo);line-height:1.25;}
"""


def e(s):
    return escape(str(s), quote=True)


def cm(v):
    return f"{v:.2f}cm"


def pos(x, y, w, h):
    return f"left:{cm(x)};top:{cm(y)};width:{cm(w)};height:{cm(h)};"


def eixo(n):
    return EIXOS[n - 1]


# ---------------------------------------------------------------------------
# 6. COMPONENTES FIXOS
# ---------------------------------------------------------------------------
def cabecalho():
    return f"""
  <!-- CABEÇALHO FIXO: 3 faixas + rótulo + selo -->
  <div class="abs faixa" style="left:0;top:0;width:21.00cm;height:0.24cm;background:{C['dourado']};"></div>
  <div class="abs faixa" style="left:0;top:0.24cm;width:14.07cm;height:0.20cm;background:{C['vinho']};"></div>
  <div class="abs faixa" style="left:0;top:0.42cm;width:11.80cm;height:0.20cm;background:{C['teal']};"></div>
  <div class="abs rotulo-guia" style="{pos(1.27, 0.97, 10.00, 0.40)}">GUIA SIGAA</div>
  <div class="abs selo" style="{pos(17.88, 1.05, 1.85, 1.61)}"><img src="assets/logo60-selo.png" alt="UFMA 60 ANOS (1966–2026)"></div>"""


def rodape(numero):
    return f"""
  <!-- RODAPÉ FIXO: barra bordô + unidade + numeração dourada em 2 dígitos -->
  <div class="rodape"><span class="unidade">DIOAC | PROEN | UFMA</span><span class="numero">{numero}</span></div>"""


def caixa_html(cx):
    return f"""
  <div class="abs caixa" data-bloco="{e(cx['titulo'])}" style="{pos(cx['x'], cx['y'], cx['w'], cx['h'])}">
    <div class="filete" style="background:{cx['filete']};"></div>
    <div class="interno"><div class="ct">{e(cx['titulo'])}</div><div class="cx">{e(cx['texto'])}</div></div>
  </div>"""


def tela_html(t, idx):
    rot = ""
    if t.get("rotulo"):
        # Rótulo da etapa dentro do próprio espaço reservado (não colide com o rótulo da seção)
        rot = (f'<div class="abs lb-tela" style="left:0.20cm;top:0.12cm;'
               f'width:{cm(t["w"] - 0.40)};height:0.38cm;">{e(t["rotulo"])}</div>')
    return f"""
  <div class="abs reserva" data-reserva="tela-sigaa" style="{pos(t['x'], t['y'], t['w'], t['h'])}">
    {rot}
    <div>ESPAÇO RESERVADO PARA A TELA DO SIGAA<br>
    x={t['x']:.2f} cm · y={t['y']:.2f} cm · {t['w']:.2f} cm × {t['h']:.2f} cm</div>
  </div>"""


# ---------------------------------------------------------------------------
# 7. TEMPLATES
# ---------------------------------------------------------------------------
def template_a():
    return f"""<section class="pagina capa" id="pag-01" data-template="A" data-pagina="01">
  <!-- TEMPLATE A — CAPA | fundo #5E0C2A | sem cabeçalho/rodapé fixo -->
  <div class="abs logo60" style="{pos(5.56, 2.25, 9.89, 8.60)}">
    <img src="assets/logo60-capa.png" alt="UFMA 60 ANOS (1966–2026)"></div>
  <div class="abs capa-titulo" style="{pos(1.27, 12.00, 18.46, 1.60)}">GUIA SIGAA — COORDENAÇÃO</div>
  <div class="abs capa-tarja" style="{pos(5.49, 13.95, 11.22, 1.17)}">COORDENAÇÃO DE CURSO DE GRADUAÇÃO</div>
  <div class="abs capa-frase" style="{pos(1.27, 15.75, 18.46, 1.30)}">Orientações práticas para a gestão acadêmica</div>
  <div class="abs capa-assinatura" style="{pos(1.27, 27.50, 18.46, 0.45)}">DIOAC | PROEN | UFMA | 2026</div>
</section>"""


def template_b():
    blocos = []
    y = 5.30
    for nome, cargo in AUTORIDADES:
        blocos.append(f"""
  <div class="abs pessoa" style="{pos(1.27, y, 18.46, 1.25)}">
    <div class="nome">{e(nome)}</div><div class="cargo">{e(cargo)}</div></div>""")
        y += 1.55
    y += 0.45
    blocos.append(f"""
  <div class="abs equipe-rotulo" style="{pos(1.27, y, 18.46, 0.50)}">EQUIPE DA DIOAC/PROEN</div>""")
    y += 0.75
    # Pares equilibrados por comprimento: nenhuma linha ultrapassa a largura útil
    pares = [
        [EQUIPE_DIOAC[0], EQUIPE_DIOAC[1]],
        [EQUIPE_DIOAC[2], EQUIPE_DIOAC[5]],
        [EQUIPE_DIOAC[3], EQUIPE_DIOAC[6]],
        [EQUIPE_DIOAC[4], EQUIPE_DIOAC[7]],
        [EQUIPE_DIOAC[8], EQUIPE_DIOAC[9]],
        [EQUIPE_DIOAC[10]],
    ]
    for par in pares:
        linha = " · ".join(par)
        blocos.append(f"""
  <div class="abs equipe-linha" style="{pos(1.27, y, 18.46, 0.75)}">{e(linha)}</div>""")
        y += 0.95
    return f"""<section class="pagina" id="pag-02" data-template="B" data-pagina="02">{cabecalho()}
  <!-- TEMPLATE B — EQUIPE TÉCNICA / EXPEDIENTE -->
  <div class="abs expediente-titulo" style="{pos(5.24, 2.99, 10.52, 0.90)}">EQUIPE TÉCNICA</div>
  {''.join(blocos)}{rodape('02')}
</section>"""


def template_c():
    xs = [1.27, 10.88]
    ys = [5.50, 11.60, 17.70]
    cards = []
    for i, ex in enumerate(EIXOS):
        x, y = xs[i % 2], ys[i // 2]
        itens = "".join(f"<li>{e(t)}</li>" for t in ex["topicos"])
        cards.append(f"""
  <!-- EIXO {ex['n']} | {e(ex['nome'])} | {ex['cor']} | x={x:.2f} y={y:.2f} w=8.85 h=5.55 -->
  <div class="abs card-sumario" style="{pos(x, y, 8.85, 5.55)}">
    <div class="tarja" style="background:{ex['cor']};"></div>
    <div class="abs" style="left:0.45cm;top:0.55cm;width:7.95cm;height:1.10cm;">
      <div class="card-titulo" style="color:{ex['cor']};">{ex['n']}. {e(ex['nome'])}</div></div>
    <div class="abs" style="left:0.45cm;top:1.75cm;width:7.95cm;height:3.50cm;">
      <ul>{itens}</ul></div>
  </div>""")
    return f"""<section class="pagina" id="pag-03" data-template="C" data-pagina="03">{cabecalho()}
  <!-- TEMPLATE C — SUMÁRIO VISUAL EM CARDS (2×3) + APRESENTAÇÃO -->
  <div class="abs sumario-titulo" style="{pos(1.27, 3.60, 18.46, 1.00)}">CONHEÇA OS PRINCIPAIS TÓPICOS DO GUIA</div>
  {''.join(cards)}
  <div class="abs apresentacao" style="{pos(1.27, 24.00, 18.46, 3.00)}">
    <div class="barra"></div>
    <div class="abs" style="left:0.62cm;top:0.30cm;width:17.40cm;height:2.40cm;">
      <h3>APRESENTAÇÃO</h3><p>{e(APRESENTACAO)}</p></div>
  </div>{rodape('03')}
</section>"""


def template_e(p):
    ex = eixo(p["eixo"])
    cards, seps = [], []
    xs = [1.27, 6.11, 10.95, 15.79]
    sepxs = [5.21, 10.05, 14.89]
    for i, (tt, dd) in enumerate(p["cards"]):
        cards.append(f"""
  <div class="abs card-fluxo" style="{pos(xs[i], 5.50, 3.94, 2.62)}">
    <div class="filete" style="background:{ex['cor']};"></div>
    <div class="abs" style="left:0.36cm;top:0.16cm;width:3.40cm;height:2.34cm;">
      <div class="n">0{i + 1}</div><div class="tt">{e(tt)}</div><div class="dd">{e(dd)}</div></div>
  </div>""")
    for sx in sepxs:
        seps.append(f"""
  <div class="abs separador" style="{pos(sx, 5.50, 0.90, 2.62)}">&gt;</div>""")
    etapas = []
    y = 1.00  # coordenadas relativas à área de fluxo (18,09 × 16,80 cm)
    for num, tt, dd in p["fluxo"]:
        etapas.append(f"""
  <div class="abs etapa-fluxo" style="{pos(0.33, y, 17.40, 2.60)}">
    <div class="abs" style="left:0.35cm;top:0.30cm;width:1.20cm;height:2.00cm;"><span class="num">{num}</span></div>
    <div class="abs" style="left:1.70cm;top:0.30cm;width:15.30cm;height:2.00cm;">
      <div class="tt">{e(tt)}</div><div class="dd">{e(dd)}</div></div>
  </div>""")
        y += 2.85
    return f"""<section class="pagina" id="pag-{p['numero']}" data-template="E" data-pagina="{p['numero']}"
    data-eixo="{e(ex['nome'])}" data-cor-eixo="{ex['cor']}">{cabecalho()}
  <!-- TEMPLATE E — CARDS CONCEITUAIS + ÁREA DE FLUXOGRAMA 18,09 cm | cor do eixo {ex['cor']} -->
  <div class="abs migalha" style="{pos(1.27, 2.06, 18.46, 0.50)};color:{ex['cor']};">{e(ex['nome'])}</div>
  <div class="abs titulo-func" style="{pos(1.27, 2.95, 18.46, 1.20)}">{e(p['titulo'])}</div>
  {''.join(cards)}{''.join(seps)}
  <div class="abs fluxo-area" style="{pos(1.27, 9.60, 18.09, 16.80)}">
    <div class="abs lb-bloco" style="left:0.33cm;top:0.30cm;width:17.40cm;height:0.40cm;">
      FLUXO DA ANÁLISE — PLANO DE ESTUDOS</div>
    {''.join(etapas)}
    <div class="abs caixa" style="left:0.33cm;top:12.45cm;width:17.40cm;height:3.10cm;">
      <div class="filete" style="background:{C['teal']};"></div>
      <div class="interno"><div class="ct">OBSERVAÇÃO</div><div class="cx">{e(p['observacao'])}</div></div>
    </div>
  </div>{rodape(p['numero'])}
</section>"""


def template_d(p):
    ex = eixo(p["eixo"])
    # Caminho no SIGAA
    trilha = "<br>".join(e(t) for t in p["caminho"])
    # Passos
    passos = []
    for i, (tt, dd) in enumerate(p["passos"], start=1):
        if p["layout"] == "coluna":
            x, y, w, h = 1.27, 8.10 + (i - 1) * 1.55, 7.00, 1.50
        else:
            x = 1.27 if i % 2 == 1 else 10.83
            y = 8.10 if i <= 2 else 10.55
            w, h = 8.85, 2.25
        passos.append(f"""
  <!-- PASSO {i} -->
  <div class="abs passo" data-passo="{i}" style="{pos(x, y, w, h)}">
    <div class="badge">{i}</div>
    <div class="txt"><span class="st">{e(tt)}</span><span class="sd">{e(dd)}</span></div>
  </div>""")
    # Caixas de destaque
    caixas = "".join(caixa_html(cx) for cx in p["caixas"])
    # Telas reservadas
    telas = "".join(tela_html(t, i) for i, t in enumerate(p["telas"], start=1))
    return f"""<section class="pagina" id="pag-{p['numero']}" data-template="D" data-pagina="{p['numero']}"
    data-eixo="{e(ex['nome'])}" data-cor-eixo="{ex['cor']}" data-layout="{p['layout']}">{cabecalho()}
  <!-- TEMPLATE D — PROCEDIMENTO | cor exata do eixo: {ex['cor']} | {e(ex['nome'])} -->
  <div class="abs migalha" style="{pos(1.27, 2.06, 18.46, 0.50)};color:{ex['cor']};">{e(ex['nome'])}</div>
  <div class="abs titulo-func" style="{pos(1.27, 2.95, 18.46, 1.20)}">{e(p['titulo'])}</div>
  <div class="abs caminho" style="{pos(1.27, 4.64, 18.46, p['caminho_altura'])}">
    <div class="lb" style="top:50%;transform:translateY(-50%);">CAMINHO NO SIGAA</div>
    <div class="tr" style="top:50%;transform:translateY(-50%);">{trilha}</div>
  </div>
  <div class="abs lb-bloco" style="{pos(1.27, 7.49, 18.46, 0.40)}">COMO FAZER</div>
  {''.join(passos)}
  {caixas}
  <div class="abs lb-tela" style="{pos(1.27, p['label_tela_y'], 18.46, 0.42)}">TELA DO SIGAA</div>
  {telas}
  <div class="abs legenda" style="{pos(1.27, p['legenda_y'], 18.46, 0.45)}">Fonte: SIGAA, 2026</div>
  {rodape(p['numero'])}
</section>"""


def html_completo():
    partes = [
        template_a(), template_b(), template_c(), template_e(PAGINA_E),
        *(template_d(p) for p in PAGINAS_D),
    ]
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Guia SIGAA — Coordenação de Curso | DIOAC | PROEN | UFMA | 2026</title>
<style>{CSS}</style>
</head>
<body>
<!-- PÁGINA A4 VERTICAL: 21,00 cm × 29,70 cm — @page size:A4 portrait; margin:0 -->
{''.join(partes)}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# 8. MEMORIAL DESCRITIVO (especificação explícita página por página)
# ---------------------------------------------------------------------------
def especificacao():
    L = []
    L.append("""# ESPECIFICAÇÃO EDITORIAL — GUIA SIGAA | COORDENAÇÃO DE CURSO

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
""")

    L.append("""## PÁGINA 01 — Template A (CAPA)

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
""" + "\n".join(f"| {n} | {c} | {5.30 + i * 1.55:.2f} cm |" for i, (n, c) in enumerate(AUTORIDADES)) + f"""

- **Rótulo da equipe:** `EQUIPE DA DIOAC/PROEN` (Arial Bold 12 pt, `#7D1237`), y={5.30 + 4 * 1.55 + 0.45:.2f} cm.
- **Equipe técnica (nomes exatos, em CAIXA ALTA, 10,5 pt, linhas centralizadas):**
""" + "\n".join(f"  - `{n}`" for n in EQUIPE_DIOAC) + """
- **Caminho / Passos / Caixa de destaque / Tela do SIGAA:** não se aplicam ao Template B.

## PÁGINA 03 — Template C (SUMÁRIO VISUAL EM CARDS + APRESENTAÇÃO)

- **Template:** C. Cabeçalho e rodapé fixos aplicados; numeração `03`.
- **Título exato:** `CONHEÇA OS PRINCIPAIS TÓPICOS DO GUIA` — x=1,27 cm, y=3,60 cm, Arial Bold 22 pt, `#7D1237`.
- **Grade rígida:** 2 colunas × 3 linhas; cards brancos `#FFFFFF`, borda `#E2DACD`, 8,85 cm × 5,55 cm; colunas x=1,27 / 10,88 cm; linhas y=5,50 / 11,60 / 17,70 cm; tarja superior de 0,32 cm na cor do eixo; título Arial Bold 13 pt na cor da tarja; subtópicos Arial Regular 12 pt `#333333`.

""")
    xs, ys = [1.27, 10.88], [5.50, 11.60, 17.70]
    for i, ex in enumerate(EIXOS):
        L.append(f"""### Card {i + 1} — EIXO {ex['n']} | cor `{ex['cor']}` | x={xs[i % 2]:.2f} cm, y={ys[i // 2]:.2f} cm, 8,85 × 5,55 cm
- **Título exato:** `{ex['n']}. {ex['nome']}`
- **Subtópicos exatos:** {"; ".join(f"`{t}`" for t in ex['topicos'])}
""")
    L.append(f"""- **Caixa APRESENTAÇÃO:** x=1,27 cm, y=24,00 cm, 18,46 cm × 3,00 cm; fundo `#FFF9EE`, borda `#E2DACD`, barra vertical esquerda 0,30 cm `#7D1237`; título `APRESENTAÇÃO` Arial Bold 10 pt `#7D1237`; texto Arial 11 pt `#333333`:
  > {APRESENTACAO}
- **Tela do SIGAA:** não se aplica ao Template C (a base é ocupada pela caixa de Apresentação, 18,46 cm × 3,00 cm).
""")

    # Template E
    ex = eixo(PAGINA_E["eixo"])
    L.append(f"""## PÁGINA 04 — Template E (FLUXOGRAMA / CARDS CONCEITUAIS)

- **Template:** E. **Cor exata do eixo temático:** `{ex['cor']}` — {ex['nome']}. Cabeçalho e rodapé fixos; numeração `04`.
- **Breadcrumb exato:** `{ex['nome']}` (Arial Bold 10 pt, CAIXA ALTA, `{ex['cor']}`), x=1,27 cm, y=2,06 cm.
- **Título exato:** `{PAGINA_E['titulo']}` — Arial Bold 24 pt, `#191919`, x=1,27 cm, y=2,95 cm.
- **4 cards horizontais sequenciais** (brancos, borda `#DDD8CF`, filete lateral esquerdo 0,20 cm `{ex['cor']}`), cada um com 3,94 cm × 2,62 cm, y=5,50 cm, x=1,27 / 6,11 / 10,95 / 15,79 cm, separados por `>` em Arial Bold 14 pt `#D9A441` (x=5,21 / 10,05 / 14,89 cm):
""")
    for i, (tt, dd) in enumerate(PAGINA_E["cards"], 1):
        L.append(f"  {i}. **{tt}** — texto exato: `{dd}`")
    L.append(f"""- **Área de fluxograma:** x=1,27 cm, y=9,60 cm, largura total 18,09 cm, altura 16,80 cm; rótulo `FLUXO DA ANÁLISE — PLANO DE ESTUDOS`; 4 etapas de 17,40 cm × 2,60 cm:
""")
    for num, tt, dd in PAGINA_E["fluxo"]:
        L.append(f"  - `{num}` **{tt}** — texto exato: `{dd}`")
    L.append(f"""- **Caixa OBSERVAÇÃO** (filete `#12A5A6`, fundo `#FFF9EE`), 17,40 cm × 3,10 cm: `{PAGINA_E['observacao']}`
- **Caminho / Passos 1–4 / Tela do SIGAA:** não se aplicam ao Template E; a área de 18,09 cm é integralmente dedicada ao fluxograma visual.
""")

    # Template D pages
    for p in PAGINAS_D:
        ex = eixo(p["eixo"])
        L.append(f"""## PÁGINA {p['numero']} — Template D (PROCEDIMENTO / FUNCIONALIDADE)

- **Template:** D · **Layout dos passos:** `{p['layout']}`. Cabeçalho e rodapé fixos; numeração `{p['numero']}`.
- **Cor exata do eixo temático:** `{ex['cor']}` — {ex['nome']}.
- **Breadcrumb exato:** `{ex['nome']}` — x=1,27 cm, y=2,06 cm, Arial Bold 10 pt, CAIXA ALTA, `{ex['cor']}`.
- **Título exato:** `{p['titulo']}` — x=1,27 cm, y=2,95 cm, largura=18,46 cm, Arial Bold 24 pt, `#191919`.
- **Caixa CAMINHO NO SIGAA:** x=1,27 cm, y=4,64 cm, 18,46 cm × {p['caminho_altura']:.2f} cm, `#F2EEE6`; rótulo `CAMINHO NO SIGAA` em x=1,85 cm, Arial Bold 9 pt `#6B6B6B`; **caminho exato** em x=5,55 cm, Arial Bold 10,5 pt `#7D1237`:
""")
        for t in p["caminho"]:
            L.append(f"  - `{t}`")
        L.append(f"""- **Rótulo da seção:** `COMO FAZER` — x=1,27 cm, y=7,49 cm, Arial Bold 9 pt, `#6B6B6B`.
- **Passos 1–4** (badge sólido `#7D1237` de 0,88 cm × 0,80 cm, número branco Arial Bold 10,5 pt; título Bold 10,5 pt `#191919`; descrição Regular 10,5 pt `#6B6B6B`):
""")
        for i, (tt, dd) in enumerate(p["passos"], 1):
            L.append(f"  {i}. **{tt}** — `{dd}`")
        if p["layout"] == "coluna":
            L.append("  - Posições: x=1,27 cm, largura=7,00 cm; y=8,10 / 9,65 / 11,20 / 12,75 cm; altura=1,50 cm.\n")
        else:
            L.append("  - Posições: colunas x=1,27 e 10,83 cm (8,85 cm); linhas y=8,10 e 10,55 cm (2,25 cm).\n")
        if p["caixas"]:
            L.append("- **Caixa(s) de destaque** (fundo `#FFF9EE`, borda `#E2DACD`, filete vertical 0,22 cm, título Arial Bold 9,5 pt `#7D1237`, texto Arial 10,5 pt `#6B6B6B`):")
            for cx in p["caixas"]:
                L.append(f"  - **{cx['titulo']}** — filete `{cx['filete']}`, x={cx['x']:.2f} cm, y={cx['y']:.2f} cm, {cx['w']:.2f} cm × {cx['h']:.2f} cm; texto exato: `{cx['texto']}`")
            L.append("")
        else:
            L.append("- **Caixa de Observação/Regulamentação:** não há caixa lateral nesta página (variante em grade 2 colunas).\n")
        L.append(f"""- **Rótulo TELA DO SIGAA:** `TELA DO SIGAA` — x=1,27 cm, y={p['label_tela_y']:.2f} cm, Arial Bold 9 pt, `#7D1237`.
- **Espaço(s) reservado(s) com dimensões exatas para a Tela do SIGAA:**
""")
        for i, t in enumerate(p["telas"], 1):
            rot = f"; rótulo da etapa `{t['rotulo']}`" if t.get("rotulo") else ""
            L.append(f"  - Imagem {i}: x={t['x']:.2f} cm, y={t['y']:.2f} cm, largura={t['w']:.2f} cm, altura={t['h']:.2f} cm{rot}.")
        L.append(f"""- **Legenda obrigatória:** `Fonte: SIGAA, 2026` — x=1,27 cm, y={p['legenda_y']:.2f} cm, Arial Regular 10,5 pt, `#6B6B6B`.
""")

    L.append("""---

## Observações de produção (divergências declaradas, não alterações de grid)

1. As capturas de tela do SIGAA do guia do discente (36 imagens extraídas do PDF de referência) mostram telas do **Portal do Discente**. Como este guia é do **Portal da Coordenação**, nenhuma foi reaproveitada: cada página D traz o espaço reservado com as dimensões exatas, pronto para receber a captura correta, e a legenda `Fonte: SIGAA, 2026`.
2. O selo e o logo da capa usam os **arquivos nativos oficiais** `logo60-capa.png` e `logo60-selo.png` da pasta `assets/` do modelo no Google Drive (1718 × 1494 px, RGBA com fundo transparente). A proporção de 1,15 é exatamente a das caixas de 9,89 × 8,60 cm e 1,85 × 1,61 cm, portanto não há recorte, distorção ou sobra. A versão anterior (marca de 380 × 232 px embutida em `assistente-dioac/`) foi substituída por esses originais.
3. No PDF gerado por Chromium em Linux, `Arial` é substituído por `Liberation Sans` (metrica compatível) e `Lucida Handwriting` por itálico da mesma família. No navegador do usuário, com as fontes instaladas, a composição usa as fontes originais.
4. Textos, caminhos no SIGAA e normas citadas vêm do **Manual do Coordenador SIGAA 2026 (PROEN/UFMA)** presente na base do Assistente DIOAC e do **Guia SIGAA — Discente de Graduação** (equipe técnica). Nenhum procedimento, prazo ou norma foi inventado.
""")
    return "\n".join(L)


if __name__ == "__main__":
    html = "\n".join(line.rstrip() for line in html_completo().splitlines()) + "\n"
    (ROOT / "Guia_SIGAA_Coordenacao.html").write_text(html, encoding="utf-8")
    (ROOT / "ESPECIFICACAO_EDITORIAL.md").write_text(especificacao(), encoding="utf-8")
    print("HTML:", (ROOT / "Guia_SIGAA_Coordenacao.html").stat().st_size, "bytes")
    print("Especificação:", (ROOT / "ESPECIFICACAO_EDITORIAL.md").stat().st_size, "bytes")
    print("Páginas:", 4 + len(PAGINAS_D))
