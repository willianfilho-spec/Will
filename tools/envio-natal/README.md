# Envio automático de mensagem de Natal — DIOAC

Mensagem de Natal enviada **automaticamente em 24/12 às 19h** para os parceiros da
DIOAC, a partir do e-mail institucional **dioac.proen@ufma.br**.

Tudo roda dentro do Google (Apps Script), na própria conta da DIOAC. Não precisa
instalar nada, não precisa deixar computador ligado e não precisa guardar senha
em lugar nenhum.

---

## Por que Apps Script e não um script com SMTP

O e-mail da UFMA é Google Workspace (o webmail é o Gmail). Desde **maio de 2025**
o Google não aceita mais login por usuário e senha em programas externos
(o tal "acesso de apps menos seguros"). Restam duas opções: OAuth (checagem de
autorização a cada instalação) ou *app password* (que exige verificação em duas
etapas e é cancelada sozinha quando a senha da conta muda).

O Apps Script fica de fora dessa briga: ele roda **dentro** da conta Google, com a
autorização que você concede uma única vez na tela. É o caminho mais curto e o
mais estável para o que você precisa — e é ele que a UFMA já usa em planilhas.

---

## O que você vai ter no final

| Item | Onde fica |
|---|---|
| Lista de parceiros | sua planilha do Google (aba `Parceiros`) |
| Código do envio | Apps Script vinculado à planilha |
| Cartão no corpo do e-mail | desenhado em HTML pelo próprio script (~2,5 KB, sem imagem) |
| Agendamento | 24/12/2026, 19h (fuso America/Fortaleza) |
| Controle de quem recebeu | colunas `Status` e `Data envio` da planilha |
| Histórico dos envios | aba `Historico`, criada pelo próprio script |
| Cancelamento | uma função (`removerGatilhos`) |

---

## Antes de começar (5 minutos)

1. **Estar logado no Google com a conta `dioac.proen@ufma.br`.** Se você tem mais
   de uma conta no navegador, abra uma janela anônima e entre só com a da DIOAC —
   assim não tem risco de o e-mail sair da conta pessoal.
2. **Ter a planilha dos parceiros** com, no mínimo, duas colunas: nome e e-mail.
   Se a lista veio num `.csv` (por exemplo, exportação do Google Contacts),
   importe no Google: **Arquivo → Importar → Fazer upload → Importar dados**.

### Formato da planilha

Na **linha 1** (cabeçalho), com estes nomes — o script reconhece variações:

| Coluna | Obrigatória | Aceita também |
|---|---|---|
| `Nome` | sim | Parceiro, Contato, Nome completo |
| `E-mail` | sim | Email, Endereço de e-mail, Endereço eletrônico |
| `Instituição` | não | Instituicao, Órgão, Empresa, Unidade, Lotação |
| `Status` | não | Situação, Status do envio |
| `Data envio` | não | Data do envio, Enviado em |
| `Erro` | não | Observação, Falha |

Detalhes que importam:

- O cabeçalho tem que estar na **linha 1**. Linhas em branco no meio da lista são
  ignoradas.
- A aba tem que se chamar **`Parceiros`**. Se a sua planilha já tem outro nome,
  mude uma linha no script (veja o passo 3).
- Deixe a coluna `Status` **vazia** para os parceiros que ainda vão receber. O
  script escreve `ENVIADO`, `ERRO` ou `IGNORADO` sozinho — e nunca reenvia para
  quem já está como `ENVIADO`.
- Se a sua planilha já existir com outros cabeçalhos, não precisa refazer nada:
  o script só lê as colunas que reconhece.

### Exportação do Google Contacts

Se a lista veio do **contatos.google.com** (Exportar → Google CSV), pode usar
como está — não precisa renomear nada. O script reconhece:

| Coluna do Google Contacts | O que o script faz |
|---|---|
| `First Name` + `Last Name` | junta os dois e forma o nome |
| `E-mail 1 - Value` | usa como endereço de envio |
| `Organization Name` | vira a instituição (usada no texto) |
| `File As` | alternativa, se não houver nome próprio |

Os demais campos (telefone, aniversário, rótulos, segunda caixa postal) são
ignorados. Se `Organization Name` estiver vazio, a mensagem usa "sua equipe" no
lugar da instituição.

---

## Passo a passo

### Passo 1 — Abrir o Apps Script

Duas formas, escolha uma:

**A) A partir da planilha (recomendado, é o mais simples)**
1. Abra a planilha dos parceiros no Google Sheets.
2. Menu **Extensões → Apps Script**.
3. O editor abre já vinculado à planilha. Nesse caso você **não precisa** informar
   o ID da planilha no código.

**B) Projeto avulso**
1. Acesse [script.google.com](https://script.google.com) estando logado como
   `dioac.proen@ufma.br`.
2. Clique em **Novo projeto**.

### Passo 2 — Colar o código

1. Apague o conteúdo que aparece (`function myFunction() { ... }`).
2. Cole todo o conteúdo de [`Codigo.gs`](Codigo.gs) desta pasta.
3. Clique em **Salvar** (ícone de disquete ou `Ctrl+S`).

### Passo 3 — Ajustar duas linhas, se preciso

No topo do arquivo, dentro de `CONFIG`:

```js
PLANILHA_ID: '',          // deixe vazio se você usou a forma A do passo 1
ABA_PARCEIROS: 'Parceiros',   // troque pelo nome real da aba, se for outro
```

Se usou a forma B (projeto avulso), cole o **link** da planilha em
`PLANILHA_ID`:

```js
PLANILHA_ID: 'https://docs.google.com/spreadsheets/d/xxxxxxxx/edit',
```

### Passo 4 — Conferir o cartão (não precisa fazer nada)

O cartão **já está dentro do código**. Ele é desenhado em HTML pelo próprio
script, no momento do envio: moldura dourada, fundo vinho, emblema dos 60 anos,
título, saudação, mensagem, assinatura e rodapé. Não há imagem anexa, não há
arquivo no Drive, não há nada para subir em lugar nenhum.

Rode **`verificarConfiguracao`** e confira:

```json
"cartao": { "ativo": true, "tema": "vinho", "larguraPx": 600 }
```

Por que HTML e não o PNG do cartão:

| | Cartão em HTML (atual) | PNG anexado/inline |
|---|---|---|
| Peso no e-mail | ~2,5 KB | 1,2 MB |
| Nítidez | vetorial, fica perfeito em qualquer tela | depende da resolução |
| Imagem bloqueada | nunca — é texto | alguns clientes bloqueiam |
| Acessibilidade | texto legível por leitor de tela | imagem sem descrição |
| Manutenção | edita as cores e os textos no `CONFIG` | precisa gerar e subir outro arquivo |

Para mudar o visual, mexa no `CONFIG`:

```js
CARTAO_ATIVO: true,        // false = envia só o texto, sem cartão
CARTAO_TEMA: 'vinho',      // 'vinho', 'creme' ou 'noite'
CARTAO_LARGURA_PX: 600,    // largura máxima no e-mail
CARTAO_TITULO: 'Feliz Natal',
CARTAO_SUBTITULO: 'E UM EXCELENTE 2027!',
SAUDACAO: 'Olá, {nome},',  // {nome} vira o nome de cada parceiro
```

Os textos da mensagem ficam em `MENSAGEM`, `DESPEDIDA`, `ASSINATURA` e `RODAPE`.
O `{nome}` e o `{instituicao}` são trocados pelos dados de cada linha da
planilha; se a instituição estiver vazia, o texto usa "sua equipe".

> O PNG do cartão (arte de referência) não é mais necessário: o script desenha
> tudo em HTML. Se quiser ver o resultado antes de enviar, abra
> [`previa-do-cartao.html`](previa-do-cartao.html) no navegador.

### Passo 5 — Configurar o fuso horário

Este é o passo que mais causa erro. O agendamento usa o fuso do **projeto**, não o
do seu computador.

1. No editor do Apps Script, clique na engrenagem **⚙ Configurações do projeto**
   (menu lateral esquerdo).
2. Em **Fuso horário**, escolha **`(GMT-03:00) America/Fortaleza`** — é o fuso do
   Maranhão, sem horário de verão.
3. Clique em **Salvar configurações**.

> Sem isso, o envio pode sair às 19h de outro país.

### Passo 6 — Autorizar o script (só uma vez)

1. No topo do editor, ao lado do botão **Executar**, há uma lista de funções.
   Escolha **`verificarConfiguracao`**.
2. Clique em **Executar**.
3. Aparece a tela "Este projeto não foi verificado pelo Google" (ou
   "Autorização necessária"). É normal: o script é seu, não de uma empresa.
   Clique em **Avançado → Ir para (nome do projeto) (não seguro)** e depois
   **Permitir**.
4. Abra **Execuções** (ícone de relógio, no menu lateral) para ver o resultado.

O que deve aparecer no log:

```json
{
  "contaLogada": "dioac.proen@ufma.br",
  "fusoDoScript": "America/Fortaleza",
  "modoTeste": true,
  "cotasRestantesHoje": 1500,
  "planilha": "Parceiros DIOAC",
  "colunasReconhecidas": { "nome": 1, "email": 2, "instituicao": 3 },
  "totalDeLinhas": 42,
  "pendentes": 42,
  "semEmailValido": 0
}
```

Se aparecer `"aviso"` ou `"avisoFuso"`, corrija antes de seguir — o log diz o que
está errado.

### Passo 7 — Teste controlado (envia 1 e-mail para você)

1. Ainda em `CONFIG`, defina para onde vai o teste:

   ```js
   EMAIL_TESTE: 'seu.email@ufma.br',
   ```

2. Execute a função **`testarEnvio`**.
3. Confira a caixa de entrada (e o spam) desse e-mail. O assunto vem com
   `[TESTE]` na frente e a planilha **não** é alterada.

É aqui que você confere o texto, a formatação e o nome do remetente.

### Passo 8 — Simulação (não envia nada)

Com `SO_TESTE: true` (o padrão), execute **`enviarMensagemNatal`**.

No log aparece uma linha por parceiro:

```
[simulação] para ana@exemplo.br — assunto: Feliz Natal — DIOAC · PROEN/UFMA — linha 2
```

e no fim o resumo:

```
SIMULAÇÃO (nada foi enviado)
Linhas na planilha: 42
Seriam enviados: 42
Já estavam enviados (ignorados): 0
...
```

Confira se a contagem bate com a sua lista e se os nomes estão certos. Nada foi
enviado e nada foi gravado na planilha.

### Passo 9 — Liberar o envio e agendar

1. Troque uma linha:

   ```js
   SO_TESTE: false,
   ```

2. Salve (`Ctrl+S`).
3. Execute a função **`criarGatilho`**.

O log mostra:

```
Agendado para Thu Dec 24 2026 19:00:00 GMT-0300 (fuso do script: America/Fortaleza).
Se SO_TESTE estiver true, o agendamento só vai simular. Troque para false antes.
```

Pronto. O envio acontece sozinho no dia 24 às 19h.

> **Sobre o horário:** o gatilho de horário do Apps Script dispara numa janela de
> até ~15 minutos a partir da hora marcada. Ou seja: sai entre 19h00 e 19h15, não
> necessariamente no minuto exato. Para mensagem de Natal, isso não muda nada.

### Passo 10 — Conferir depois do envio

No dia 25 de manhã:

1. Abra **Execuções** no Apps Script: cada execução aparece com o status e o log.
2. Abra a planilha: a coluna `Status` deve estar `ENVIADO` para os parceiros que
   receberam, com a data em `Data envio`.
3. Abra a aba **`Historico`**: uma linha por e-mail, com data, parceiro, e-mail,
   instituição, resultado e detalhe do erro, se houver.

---

## Operações do dia a dia

| Preciso... | Função |
|---|---|
| Ver o diagnóstico (conta, fuso, colunas, pendentes) | `verificarConfiguracao` |
| Enviar um e-mail de teste para mim | `testarEnvio` |
| Simular sem enviar | deixar `SO_TESTE: true` e rodar `enviarMensagemNatal` |
| Enviar de verdade agora | `SO_TESTE: false` e rodar `enviarMensagemNatal` |
| Agendar para 24/12 19h | `criarGatilho` |
| Ver os agendamentos | `listarGatilhos` |
| **Cancelar o envio agendado** | `removerGatilhos` |
| Reenviar só para quem falhou | apagar o `ERRO` da coluna Status e rodar `enviarMensagemNatal` de novo |

**Reenviar para quem falhou:** apague o conteúdo da célula em `Status` (e em
`Erro`) da linha que deu `ERRO`. Na próxima execução, o script trata a linha como
pendente e tenta de novo. Quem está como `ENVIADO` não é tocado.

**Cancelar tudo:** execute `removerGatilhos`. O agendamento some e nada mais é
enviado. A planilha e o histórico ficam intactos.

---

## Problemas comuns

| Mensagem / sintoma | Causa | O que fazer |
|---|---|---|
| A aba `Parceiros` não existe | a aba tem outro nome (comum ao importar `.csv`) | se for a única aba da planilha, o script a usa sozinho; se houver várias, o erro lista os nomes e você ajusta `ABA_PARCEIROS` |
| `Não reconheci as colunas de nome e e-mail` | cabeçalho diferente ou fora da linha 1 | renomeie para `Nome` e `E-mail` na linha 1 |
| `Este script não está vinculado a uma planilha` | projeto avulso sem ID | cole o link em `PLANILHA_ID` |
| A planilha é `.xlsx` | o Apps Script não vincula arquivo do Excel | **Arquivo → Salvar como Google Planilhas** e use a cópia |
| `Você está logado como ...` no diagnóstico | conta errada no navegador | refaça o login com `dioac.proen@ufma.br` |
| Envio saiu em outro horário | fuso do projeto errado | configure `America/Fortaleza` (passo 5) |
| `Serviço invocado muitas vezes` | muitas execuções seguidas | aguarde alguns minutos; não rode em loop |
| `Cota excedida` | limite diário de e-mails da conta | o script registra `ERRO`; rode de novo no dia seguinte |
| Parceiro não recebeu | spam / filtro da instituição dele | peça para ele marcar como "não é spam" e reenvie |
| Tela "app não verificado" | normal em script próprio | **Avançado → Ir para (projeto) (não seguro) → Permitir** |
| `Tema "xxx" não existe` | `CARTAO_TEMA` com valor errado | use `vinho`, `creme` ou `noite` |
| O e-mail chegou sem o cartão | `CARTAO_ATIVO: false` | troque para `true` |

---

## Cuidados e limites

- **Cota diária.** Contas Google Workspace enviam em geral até 1.500 e-mails por
  dia. O script verifica a cota no diagnóstico e respeita o limite de
  `LIMITE_POR_EXECUCAO` (400 por execução, de fábrica). Para listas maiores, rode
  novamente depois: quem já recebeu está marcado e não recebe de novo.
- **Um e-mail por parceiro.** Ninguém vê o endereço dos outros, o que evita
  vazamento de contatos e aquele aspecto de "disparo em massa". Foi a opção
  escolhida nesta configuração.
- **Dados no lugar certo.** A lista de parceiros fica na planilha do Google, no
  Drive da instituição. Nada de contato vai para o GitHub: este repositório é
  público. A pasta tem um `.gitignore` que bloqueia `.csv` e `.xlsx`.
- **Texto editável.** A mensagem inteira está em `CONFIG.MENSAGEM`, no topo do
  `Codigo.gs`. Os campos `{nome}` e `{instituicao}` são trocados pelos dados de
  cada linha. Se a instituição estiver vazia, o texto usa "sua equipe".
- **Assinatura.** Equipe DIOAC / PROEN / UFMA, com telefone e e-mail da Diretoria,
  conforme a configuração atual.

---

## Ver o cartão antes de enviar

Abra [`previa-do-cartao.html`](previa-do-cartao.html) no navegador (dois cliques).
A prévia é gerada pelo próprio `Codigo.gs`, então mostra exatamente o que vai sair
no e-mail — inclusive com nome e instituição de exemplo. Ela traz os três temas,
para você escolher.

Depois de mudar textos ou cores no `CONFIG`, regenere a prévia:

```bash
node testes/gerar-previa.js
```

---

## Testes

A lógica do script é testada fora do Google, com versões falsas dos serviços
(planilha, Gmail, agendador), em [`testes/teste-codigo.js`](testes/teste-codigo.js).

```bash
node testes/teste-codigo.js
```

Cobertura atual: leitura de cabeçalhos (com e sem acento, variações de nome),
simulação, envio personalizado, idempotência (não reenviar), e-mail inválido,
e-mail duplicado, falha isolada sem interromper a lista, erro claro de cabeçalho
ausente, criação e substituição do agendamento, recusa de data no passado, avisos
de fuso e de conta, a versão HTML, o cartão desenhado no corpo do e-mail (cores,
título, emblema, personalização, tema alternativo) e o e-mail sem cartão.

**O que os testes não cobrem:** a autorização real na tela do Google, a entrega
de fato na caixa do parceiro e o comportamento do gatilho dentro da infraestrutura
do Google. Esses três pontos só se confirmam com o teste controlado do passo 7 e
com a simulação do passo 8.

---

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `Codigo.gs` | o script que vai para o Apps Script |
| `README.md` | este passo a passo |
| `testes/teste-codigo.js` | testes da lógica (rodam no Node) |
| `testes/gerar-previa.js` | gera a prévia do cartão a partir do `Codigo.gs` |
| `previa-do-cartao.html` | o cartão como vai chegar no e-mail (abra no navegador) |
| `.gitignore` | impede que lista de contatos entre no GitHub |
