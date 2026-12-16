# Comando mestre — gerar guia equivalente a partir do PDF

## Leitura da fonte escolhida

O arquivo efetivamente analisado foi `Guia_SIGAA_Coordenacao_18_11_2006.pptx.pdf` — **43 páginas**, A4 vertical (595 × 841 pt), metadado de título `Guia_SIGAA_Coordenacao_18_11_2006.pptx`, criado/exportado pelo Google. O conteúdo é o **Guia SIGAA — Coordenação**, não o ABPMP CBOK.

A primeira página física do anexo já é o **Sumário** (folha interna marcada como 02); não há capa nem Equipe Técnica/Expediente neste PDF. A última página é Calendário Acadêmico. “Relatórios” aparece no sumário, mas não há página de procedimento sobre relatórios no arquivo. Portanto, o comando abaixo manda reproduzir as 43 páginas efetivamente fornecidas, sem inventar as páginas que faltam. Para gerar a edição completa com capa, expediente e relatórios, será preciso anexar essas páginas/fontes.

A fonte tem texto vetorial Arial (`ArialMT`, `Arial-BoldMT`) e imagens incorporadas, inclusive capturas do Portal da Coordenação. O rodapé/numeração e a extração textual variam em algumas páginas; a paginação final deve ser conferida visualmente, não confiada apenas ao OCR.

## Comando pronto para copiar e usar

```text
ATUE COMO DIAGRAMADOR EDITORIAL TÉCNICO, ANALISTA DE DOCUMENTOS E DESENVOLVEDOR DE PUBLICAÇÕES DIGITAIS.

ARQUIVO-FONTE
Use o PDF anexado “Guia_SIGAA_Coordenacao_18_11_2006.pptx.pdf” como fonte primária e única de conteúdo. O anexo tem 43 páginas físicas A4 verticais. Leia e inspecione TODAS as páginas, não apenas a primeira e a última. Não use como fonte de conteúdo versões anteriores do guia, conhecimento geral ou resultados de busca.

OBJETIVO
Produzir um guia institucional equivalente ao PDF fornecido, preservando sua sequência, cobertura, hierarquia visual, identidade editorial, caminhos do SIGAA, nomes de telas, passos, observações, alertas, normas citadas, tabelas, fluxos e capturas de tela. Reproduza o conteúdo que está efetivamente no PDF; não resuma, não reescreva, não atualize normas e não complete lacunas com suposições. Corrija somente erros técnicos de composição (corte, sobreposição ou quebra), sem alterar o sentido nem as palavras da fonte.

IMPORTANTE — ESCOPO REAL DA FONTE
• A página física 1 do anexo é o sumário, correspondente à folha interna 02; a capa e o expediente não estão no arquivo.
• A sequência de conteúdo termina em Calendário Acadêmico. Embora “Relatórios” conste no sumário, não existe uma página de procedimento de relatórios no PDF fornecido.
• Não fabrique capa, Equipe Técnica, página de Relatórios, caminhos, telas, nomes, prazos, normas ou etapas que não estejam presentes. Se o solicitante quiser o manual completo, peça as páginas/fontes ausentes antes de criar esses conteúdos.
• O nome do arquivo menciona “2006”, mas não infira o ano do manual pelo nome do arquivo: use datas e versões que estejam legíveis no próprio documento. O material cita SIGAA, UFMA e fontes de 2026 em páginas internas.

ETAPA 1 — EXTRAÇÃO E INVENTÁRIO
1. Faça inventário de todas as 43 páginas, na ordem física. Registre para cada uma: número físico; fólio visível (se houver); eixo temático; título/subtítulo; cada bloco textual; caminho completo do menu SIGAA; número, título e descrição de cada passo; observação/atenção/regulamentação; tabelas; fluxo; imagens incorporadas; legenda da imagem.
2. Extraia o texto selecionável do PDF. Para conteúdo que esteja em imagem, use OCR e confira visualmente contra a página renderizada. A ordem de leitura do texto extraído pode estar incorreta em páginas com colunas, cards ou capturas: valide bloco por bloco pela imagem da página.
3. Preserve acentos, maiúsculas, nomes próprios, códigos, siglas, datas, pontuação, setas do caminho, termos da interface e referências normativas exatamente como aparecem. Não corrija uma possível informação institucional sem autorização; anote divergências para revisão humana.
4. Extraia as capturas de tela e demais assets incorporados. Reutilize a imagem da página correspondente, sem redesenhar a interface do SIGAA nem substituir por captura genérica. Preserve proporção; não estique, não recorte informação da interface e não use a página inteira rasterizada como substituto do layout editável.
5. Gere antes da diagramação um manifesto por página (JSON ou Markdown) que liste os blocos e a origem de cada conteúdo. Nenhum bloco pode desaparecer silenciosamente. Se algo não for legível, marque [REVISÃO HUMANA — página N, região] e não adivinhe.

ETAPA 2 — FORMATO E IDENTIDADE EDITORIAL
• Página fixa: A4 vertical, 21,00 × 29,70 cm (595,28 × 841,89 pt), sem margens de impressão. Proibido paisagem, widescreen ou 16:9.
• Fundo das páginas internas: off-white/creme `#FCFBF8` ou `#FBF9F5`, mantendo a variação já presente na referência. A primeira página do PDF é interna, não é capa.
• Trabalhe com coordenadas absolutas em centímetros e CSS `@page { size: A4 portrait; margin: 0; }`. Uma seção HTML por página física; `break-after: page`; evitar redimensionamento automático.
• Margens editoriais laterais usuais: aproximadamente 1,27 cm. Não deslocar os elementos fixos para “caber” conteúdo; ajuste quebras e dimensões internas com critério editorial, preservando a hierarquia.
• Tipografia: Arial/Arial Bold, como no PDF (`ArialMT`/`Arial-BoldMT`). Títulos de procedimento aproximadamente 24 pt; título do sumário aproximadamente 22 pt; corpo predominantemente 10,5–11 pt; rótulos de seção aproximadamente 9 pt. Não substituir por Aptos nem por uma fonte decorativa.

PALETA DE EIXOS (CÓDIGOS TRAVADOS)
1. Dados Cadastrais e Comunicação — `#7D1237`
2. Regularização Acadêmica — `#12A5A6`
3. Turmas — `#D9A441`
4. Matrículas — `#2E7D59`
5. Atividades — `#B33A4B`
6. Consultas — `#6B6B6B`

Outras cores editoriais: bordô escuro `#5E0C2A`; areia do caminho `#F2EEE6`; caixas de destaque `#FFF9EE`/`#FFF8EC`; bordas `#DDD8CF`/`#E2DACD`; texto principal `#191919`/`#333333`; branco `#FFFFFF`. Se um valor do PDF variar alguns pontos RGB por antialiasing ou exportação, aplique o código canônico correspondente acima, não uma cor aproximada nova.

CABEÇALHO E RODAPÉ DAS PÁGINAS INTERNAS
• Repetir em todas as páginas internas a faixa dourada superior em largura total e as duas faixas escalonadas bordô e teal, respeitando o desenho e as proporções do modelo: dourado `#D9A441`, bordô `#7D1237`, teal `#12A5A6`.
• Rótulo pequeno “GUIA SIGAA” no alto à esquerda, cinza `#6B6B6B`.
• Selo UFMA 60 ANOS no alto à direita, com o asset original extraído da fonte/modelo; preservar proporção, transparência e legibilidade.
• Rodapé em barra bordô escuro `#5E0C2A`, largura total; “DIOAC | PROEN | UFMA” à esquerda em branco e número de página em dourado à direita, em dois dígitos quando o fólio estiver presente na referência.
• Confira cada fólio pela renderização. A extração textual do anexo tem inconsistências e a última página física não mostra rodapé legível. Não duplique números por confiar em texto repetido do PDF; documente folio ausente ou duvidoso e, se necessário, normalize a sequência física após aprovação.

COMPONENTES EDITORIAIS A REPRODUZIR
• Sumário visual: cards em grade 2 × 3, um para cada eixo, título colorido, lista de tópicos e caixa “APRESENTAÇÃO”. Manter ordem e texto do PDF.
• Procedimento padrão: eixo/breadcrumb; título; caixa “CAMINHO NO SIGAA”; opcional “QUANDO USAR”; bloco “COMO FAZER” com badges numerados; bloco(s) “OBSERVAÇÃO”, “ATENÇÃO” ou “REGULAMENTAÇÃO”; rótulo “TELA DO SIGAA”; captura original; legenda “Fonte: SIGAA, 2026” quando presente na página-fonte.
• Cards conceituais e fluxogramas: reproduzir etapas, setas, cores, títulos e descrições conforme a página original, sem transformar um fluxo em texto corrido.
• Tabelas: manter linhas, colunas, ordem e relações semânticas. Não quebrar uma linha de dados entre páginas.
• Páginas com duas funcionalidades no mesmo canvas ou procedimentos em mais de uma página devem continuar agrupadas exatamente como no PDF; não forçar uma página por procedimento.
• Caixas de destaque: fundo creme, borda fina e filete vertical teal ou dourado conforme referência; não encobrir nem comprimir texto.
• Capturas SIGAA: manter o rótulo de seção acima da imagem e a legenda imediatamente abaixo quando ambos existirem. Se uma imagem original não puder ser extraída, criar reserva com o tamanho/proporção observado e identificá-la no manifesto; nunca desenhar um screenshot fictício.

MAPA DE CONTEÚDO EXTRAÍDO (43 PÁGINAS FÍSICAS)
Use este mapa como controle de completude, não como substituto da leitura do PDF:
01. Sumário visual dos seis eixos e Apresentação.
02. Dados cadastrais — homologar nome social; busca, análise e regulamentação.
03. Dados cadastrais — atualizar dados pessoais; inclui regra para dados não editáveis.
04. Dados cadastrais — emissão de documentos: atestados, históricos e declarações.
05. Dados cadastrais — Fórum e Atendimento ao Aluno no mesmo conjunto de páginas.
06. Regularização — gestão de documentos para colação de grau.
07. Regularização — tipos de aproveitamento de estudos (automático, manual e incorporação).
08. Regularização — visão geral do aproveitamento, caminho, quando usar e observações normativas.
09. Regularização — gerenciar solicitação de aproveitamento, busca e análise pela coordenação.
10. Regularização — parecerista e homologação pela coordenação.
11. Regularização — registro de aproveitamento de disciplina sem solicitação prévia.
12. Regularização — Plano de Estudos em fluxo de quatro etapas: solicitar, analisar, homologar pagamento/isenção e executar.
13. Regularização — registro de Plano de Estudos antigo.
14. Regularização — solicitar plano para novos discentes: localizar o discente.
15. Regularização — solicitar plano para novos discentes: dados do plano, componentes e confirmação.
16. Regularização — alteração/prorrogação de Plano de Estudos.
17. Regularização — análise do Plano de Estudos do discente.
18. Regularização — homologação de pagamento/isenção.
19. Regularização — desligamento por descumprimento de Plano de Estudos.
20. Regularização — Regime de Exercícios Domiciliares: fluxo, formalização e normativas.
21. Turmas — consulta à estrutura curricular.
22. Turmas — cadastro do programa de componente.
23. Turmas — criação de turma sem solicitação.
24. Turmas — solicitação de turma regular ou de férias.
25. Turmas — gerenciamento de solicitações de turma.
26. Turmas — subturmas teórico-práticas, etapa de criação.
27. Turmas — subturmas teórico-práticas, coordenação solicitante e coordenação responsável.
28. Turmas — consulta, alteração e remoção de turmas.
29. Matrículas — permissão para extrapolar créditos mínimo/máximo.
30. Matrículas — matricular aluno ativo.
31. Matrículas — alterar situação de matrícula.
32. Matrículas — consultar plano de matrícula e cancelar matrícula de ingressante.
33. Matrículas — transferir alunos entre turmas.
34. Matrículas — analisar solicitação de disciplina isolada.
35. Atividades — atender solicitações de TCC e atividade complementar.
36. Atividades — consolidar solicitação de atividade complementar.
37. Atividades — registros de orientação, matrícula, alteração, exclusão e consolidação.
38. Atividades — cadastrar e consultar banca de TCC.
39. Atividades — registro de participação no ENADE.
40. Consultas — consulta avançada.
41. Consultas — situação da carteira de meia-passagem e pendência cadastral.
42. Consultas — atendimento socioeducacional, com duas rotas de consulta/relatório.
43. Consultas — calendário acadêmico.

ETAPA 3 — ARQUIVOS DE SAÍDA
Entregue no workspace:
1. `Guia_SIGAA_Coordenacao_equivalente.html` — documento editável, sem dependência de servidor externo; conteúdo pesquisável e coordenadas em cm.
2. `Guia_SIGAA_Coordenacao_equivalente.pdf` — exportação A4 vertical, em uma página PDF por página física do anexo (43 no total, salvo alteração aprovada pelo usuário).
3. `manifesto_conteudo.json` — inventário por página com texto/blocos, eixo, imagem, origem e estado de revisão.
4. `ESPECIFICACAO_EDITORIAL.md` — memorial com medidas, cores, hierarquia e conteúdo/telas por página.
5. `verificar.py` (ou equivalente) — verificação automática de número de páginas, dimensões, textos essenciais, imagens/legendas, cores e overflow.
6. `README.md` — como abrir, regenerar e validar.

ETAPA 4 — VALIDAÇÃO OBRIGATÓRIA ANTES DE ENTREGAR
• Renderize todas as páginas em imagens individuais e faça inspeção visual, incluindo sumário, cada variação de procedimento, fluxos, tabelas, imagens e última página.
• Confirme 43 páginas A4 portrait, aproximadamente 595,28 × 841,89 pt; nenhum PDF em paisagem ou 16:9.
• Compare cada página gerada à página-fonte correspondente: ordem, título, caminhos, passos, alertas, norma, tabelas e screenshot. Não marque como fiel sem comparar.
• Confirme cabeçalho/rodapé em todas as páginas em que aparecem na referência; folios legíveis e sequência sem duplicação acidental.
• Detecte elementos cortados, texto transbordado, colisões, imagem distorcida, legenda sobreposta, caractere acentuado ausente e texto branco invisível.
• Reabra o PDF final com uma biblioteca de PDF, extraia o texto e verifique as frases/títulos essenciais. Inspecione também as imagens renderizadas, pois texto extraído corretamente não garante diagramação correta.
• Se qualquer requisito falhar, corrija, gere novamente e repita todos os testes. Informe objetivamente o que ficou sem fonte ou não pôde ser validado.

RESULTADO ESPERADO
Um guia institucional pesquisável e pronto para impressão, visualmente coerente com o PDF de referência, sem perda ou invenção de conteúdo, acompanhado do HTML, PDF, manifesto de extração, especificação editorial e validação executável. Não declare “igual” ou “fiel” se as 43 páginas não tiverem sido comparadas uma a uma.
```

## Nota de completude

Este comando referencia **o PDF escolhido nesta conversa** e a estrutura de 43 páginas observada. Ele não transforma o anexo em texto integral neste arquivo: direciona o gerador a extrair e conferir os blocos diretamente na fonte, página a página. A sequência resumida acima serve como checklist para detectar omissões.
