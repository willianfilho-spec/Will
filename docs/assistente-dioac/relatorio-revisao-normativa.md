# Assistente DIOAC: revisão de precisão normativa

**Relatório técnico** · 30/11/2026 · base 2026-11-25.8 · arquivo `assistente-dioac/index.html`

## 1. Resumo

O Assistente DIOAC **não usa modelo de linguagem**. É uma busca local, sem rede, sobre 1.139 trechos de 27 arquivos, com regras fixas em JavaScript. O que este relatório chama de "prompt" é, no aplicativo, a lógica de código que decide o que mostrar e como rotular. Por isso a entrega tem duas partes:

1. **mudanças no código** do aplicativo, que valem hoje para quem o usa;
2. **um prompt de sistema** (anexo), com as mesmas regras, para uso da base com um modelo de linguagem.

O aplicativo já tinha boas salvaguardas: confere artigo, parágrafo, inciso e alínea no texto; mostra a redação anterior e a nova do art. 131, § 4º; separa minuta, manual e apoio por rótulo. As falhas estavam em **como a resposta era montada**: material de apoio aparecia sob o título "Fundamentação normativa", os rótulos de vigência prometiam mais do que a base sabe e o usuário não recebia, no topo, um resumo do que foi ou não conferido.

## 2. Diagnóstico

Cada achado abaixo foi reproduzido no navegador, com a rede bloqueada, antes da correção.

| # | Achado | Gravidade | Evidência |
|---|---|---|---|
| 1 | O título "Fundamentação normativa" exibia trechos da *Base de Conhecimento Acadêmico.docx* (material de apoio), inclusive com a IN 1.731.344 datada de 2023, ano que diverge do ato da base (2025). | Alta | Consulta "trancamento de curso prazo" |
| 2 | O painel do tema mostrava o *Guia de Aplicação* com "Grau de Segurança: Alta" para uma IN que não está na base. A ressalva só aparecia no fim do trecho. | Alta | Consulta "perfil inicial" |
| 3 | O rótulo "Vigente (registrada na base)" omitia que alterações posteriores não foram verificadas, embora o próprio registro diga isso. | Média | Res. 1.892/2019, qualquer artigo |
| 4 | O texto literal da Res. 1.892/2019 (versão por artigo) recebia o rótulo "Material de apoio (não normativo)". O usuário não sabia se era norma ou interpretação. | Média | Consulta "art. 145 res 1892" |
| 5 | Nenhum resumo no topo dizia o grau de segurança. Quando só havia manual ou material de apoio, nada avisava que faltava fundamento normativo. | Média | Consultas sem artigo |
| 6 | Sem o ato, a busca assumia a Res. 1.892/2019 e exibia "Correspondência conferida". A ressalva ficava no fim do bloco. | Média | Consulta "art. 3" |
| 7 | A citação dos cartões mostrava o nome do arquivo, sem espécie, número, assunto e artigo. | Baixa | Todos os cartões |
| 8 | O trecho do art. 3 trazia o cabeçalho do PDF ("Fonte: … TÍTULO II") antes do texto. | Baixa | Consulta "art. 3" |
| 9 | O aviso final não dizia que a consulta é orientativa e não vinculante. | Baixa | Todas as respostas |
| 10 | Despachos gerados a partir da consulta citavam seções de material de apoio como referência, sem ressalva de vigência. | Média | "Usar em documento" |

**Fora do alcance do código** (exigem material, não programação): a base não tem a lei federal, o Estatuto nem o Regimento Geral; 17 atos citados nas fontes não têm texto na base (entre eles as Res. 4.294/2026 e 1.983/2020); dois PDFs estão ilegíveis (Resolução 1874, sem OCR, e "resolução oficial", corrompido). Nenhuma regra de código resolve essas lacunas. O aplicativo agora as declara.

## 3. O que mudou e por quê

### 3.1 Resumo da verificação (novo, no topo de cada resposta)

Cada resposta começa com um estado, em cor, e listas separadas de constatações e limites:

| Estado | Quando ocorre | Cor |
|---|---|---|
| Dispositivo conferido no texto do ato | Artigo e subdivisões encontrados no texto | Verde |
| Dispositivo conferido, mas alterado depois | Há alteração registrada (ex.: art. 131, § 4º) | Amarela |
| Artigo localizado; trecho pedido não confirmado | Parágrafo, inciso ou alínea não achado | Amarela |
| Há atos normativos entre os trechos, sem dispositivo conferido | Busca por palavras, sem artigo indicado | Amarela |
| Sem fundamento normativo na base | Só manual, roteiro, minuta ou apoio | Vermelha |
| Ato fora da base | O ato citado não tem texto na base | Vermelha |

**Por quê:** o usuário vê em três segundos se pode citar o resultado ou se precisa conferir. Os limites (data de corte da base, revogação tácita não verificada, ato presumido) aparecem antes do texto, não depois.

### 3.2 Literal separado da interpretação

- O bloco do dispositivo passou a se chamar **"Texto literal do dispositivo"**.
- No painel do tema, **"Fundamentação normativa" só recebe texto de ato normativo**. O que vem de material de apoio vai para "Leitura de material de apoio (não é texto normativo)".
- Cada trecho do painel ganhou uma etiqueta: *Texto normativo*, *Orientação operacional*, *Minuta* ou *Material de apoio*.
- "Interpretação para a situação" passou a "Interpretação (não é texto da norma)".

**Por quê:** corrige os achados 1 e 2, que eram o principal caminho para tomar interpretação de terceiros como norma.

### 3.3 Vigência e hierarquia

- Rótulos revistos: "Vigente segundo a base", "Texto original de 2019 (não consolidado)", "Texto de 2019; dispositivo alterado depois". Cada rótulo tem uma dica (passe o mouse) com o registro de vigência e a data de corte.
- O resumo lista a vigência registrada de cada ato envolvido e, havendo alteração, quem alterou, desde quando e qual redação se aplica à data informada.
- Nova função `hierarquia()`: resolução de conselho superior (nível 3), ato de pró-reitoria (4), manual (5), minuta (6), apoio (7). Os níveis 1 e 2 (lei, Estatuto, Regimento) estão documentados, mas não têm texto na base.
- Os trechos recuperados agora aparecem em ordem hierárquica, mantendo a relevância dentro de cada nível.

**Por quê:** corrige os achados 3 e 4. A regra "prevalece o ato sobre manual e apoio" aparece sempre que a resposta mistura fontes.

**Limite assumido:** o código não decide conflitos entre CONSEPE, CONSUN e CONSAD. A competência de cada conselho vem do Estatuto, que não está na base.

### 3.4 Citação formal

Fontes normativas passam a ser citadas como "Res. 1.892/2019-CONSEPE (Normas Regulamentadoras dos Cursos de Graduação), art. 131, p. 38". O nome do arquivo fica na dica. As referências do editor de documentos usam a mesma citação.

### 3.5 Protocolo de incerteza

- Ato fora da base: estado próprio, sem bloco "texto literal".
- Ato não informado: o limite aparece no resumo ("considerei a Res. 1.892/2019").
- Só apoio ou manual: "Nenhum ato normativo da base respalda diretamente esta consulta."
- Nenhum resultado: "Sem trecho não há fundamento para orientar, então não arrisco uma resposta", seguido de exemplos de como refazer a consulta.

### 3.6 Próximos passos e aviso final

- Novo bloco "Próximos passos": informar a data do fato, abrir o documento de origem, usar "Analisar como caso" nos cinco temas com regras, enviar o ato ausente.
- Aviso final: "Consulta orientativa: não é parecer jurídico e não vincula a decisão. Confira o texto oficial vigente da UFMA (Boletim de Serviço, SEI) e a análise da unidade competente antes de decidir."

### 3.7 Documentos (despacho, parecer, minuta, relatório)

- Nova ressalva padrão: "Antes de assinar, confira no texto oficial a vigência e a redação atual de cada dispositivo citado". Ela pode ser retirada depois da conferência.
- Se nenhuma referência for ato normativo, o rascunho avisa que não há fundamento normativo conferido.
- O aviso "orientativo e não vinculante" **não** entra no corpo do documento, porque quem assina é a autoridade. Ele fica na tela de consulta.

## 4. Testes

Executados com a rede bloqueada, em Chromium sem interface (Playwright): `node assistente-dioac/testes/verificar-normativo.cjs`.

**Resultado: 23 de 23 verificações aprovadas.** Cobrem os seis estados do resumo, a separação do grupo "Fundamentação normativa", a ordem hierárquica dos cartões, o corte do cabeçalho do PDF, a redação aplicável com e sem data, a ressalva no documento, a ausência de erros de página e de acesso à rede. Um teste manual confirmou que "Analisar como caso" continua abrindo.

**Não testado:** a bateria anterior de 59 verificações, que está no pacote zip e não no repositório; abertura no Windows; impressão real em PDF pelo navegador.

## 5. Pendências

1. Incluir na base o Estatuto e o Regimento Geral (Res. 416/2022-CONSUN, citada nas fontes), para que os níveis 1 e 2 da hierarquia possam ser conferidos.
2. Obter a Res. 4.294/2026 (aproveitamento de curso técnico), a IN do perfil inicial e a Res. 1.983/2020.
3. Fazer OCR da Resolução 1874 e substituir o arquivo "resolução oficial.pdf".
4. Trocar a minuta do Calendário 2027 pela resolução publicada.
5. Registrar na base a data da última conferência de vigência de cada ato. Hoje só a Res. 4.347/2026 e o Calendário 2026 têm vigência afirmada; os demais constam como "não verificada".

## Anexo

O prompt de sistema completo está em `assistente-dioac/PROMPT-consulta-normativa.md` e é reproduzido na próxima página.
