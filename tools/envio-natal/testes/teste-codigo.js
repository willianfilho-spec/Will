/**
 * Testes do Codigo.gs
 *
 * O Apps Script não roda fora do Google, então aqui o código é executado em um
 * "Node" com versões falsas dos serviços (SpreadsheetApp, GmailApp, ScriptApp...).
 * O objetivo é provar a lógica: leitura da planilha, personalização, idempotência,
 * tratamento de erro e criação do agendamento.
 *
 * Rodar:  node testes/teste-codigo.js
 */

'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ARQUIVO_CODIGO = path.join(__dirname, '..', 'Codigo.gs');

// ---------------------------------------------------------------------------
// Versões falsas dos serviços do Apps Script
// ---------------------------------------------------------------------------

class FaixaFalsa {
  constructor(aba, linha, coluna, numLinhas, numColunas) {
    this.aba = aba;
    this.linha = linha;
    this.coluna = coluna;
    this.numLinhas = numLinhas || 1;
    this.numColunas = numColunas || 1;
  }

  getValues() {
    const matriz = [];
    for (let l = 0; l < this.numLinhas; l++) {
      const linha = [];
      for (let c = 0; c < this.numColunas; c++) {
        linha.push(this.aba.valor(this.linha + l, this.coluna + c));
      }
      matriz.push(linha);
    }
    return matriz;
  }

  setValue(valor) {
    this.aba.definir(this.linha, this.coluna, valor);
  }

  setValues(matriz) {
    for (let l = 0; l < this.numLinhas; l++) {
      for (let c = 0; c < this.numColunas; c++) {
        this.aba.definir(this.linha + l, this.coluna + c, matriz[l][c]);
      }
    }
  }
}

class AbaFalsa {
  constructor(nome, linhas) {
    this.nome = nome;
    this.celulas = {};
    (linhas || []).forEach((linha, i) => {
      (linha || []).forEach((valor, j) => {
        if (valor !== '' && valor !== null && valor !== undefined) {
          this.celulas[(i + 1) + ':' + (j + 1)] = valor;
        }
      });
    });
  }

  getName() { return this.nome; }

  valor(linha, coluna) {
    const v = this.celulas[linha + ':' + coluna];
    return v === undefined ? '' : v;
  }

  definir(linha, coluna, valor) {
    if (valor === '' || valor === null || valor === undefined) {
      delete this.celulas[linha + ':' + coluna];
    } else {
      this.celulas[linha + ':' + coluna] = valor;
    }
  }

  getRange(linha, coluna, numLinhas, numColunas) {
    return new FaixaFalsa(this, linha, coluna, numLinhas, numColunas);
  }

  getLastRow() {
    let max = 0;
    Object.keys(this.celulas).forEach((chave) => {
      max = Math.max(max, Number(chave.split(':')[0]));
    });
    return max;
  }

  getLastColumn() {
    let max = 0;
    Object.keys(this.celulas).forEach((chave) => {
      max = Math.max(max, Number(chave.split(':')[1]));
    });
    return max;
  }

  appendRow(valores) {
    const proxima = this.getLastRow() + 1;
    (valores || []).forEach((valor, j) => this.definir(proxima, j + 1, valor));
  }
}

class PlanilhaFalsa {
  constructor(nome, abas) {
    this.nome = nome;
    this.abas = {};
    (abas || []).forEach((aba) => { this.abas[aba.getName()] = aba; });
  }

  getName() { return this.nome; }
  getUrl() { return 'https://docs.google.com/spreadsheets/d/falsa'; }
  getSheetByName(nome) { return this.abas[nome] || null; }
  getSheets() { return Object.keys(this.abas).map((k) => this.abas[k]); }

  insertSheet(nome) {
    const aba = new AbaFalsa(nome, []);
    this.abas[nome] = aba;
    return aba;
  }
}

function criarAmbiente(opcoes) {
  const opt = opcoes || {};
  const planilha = opt.planilha || new PlanilhaFalsa('Parceiros DIOAC', []);
  const ambiente = {
    planilha,
    enviados: [],
    gatilhos: [],
    logs: [],
    fuso: opt.fuso || 'America/Fortaleza',
    conta: opt.conta || 'dioac.proen@ufma.br',
    cotas: opt.cotas === undefined ? 1500 : opt.cotas,
  };

  let contadorGatilho = 0;

  const servicos = {
    SpreadsheetApp: {
      openById: (id) => planilha,
      getActiveSpreadsheet: () => planilha,
    },
    GmailApp: {
      sendEmail: (para, assunto, corpo, opcoesEnvio) => {
        ambiente.enviados.push({
          para,
          assunto,
          corpo,
          html: opcoesEnvio && opcoesEnvio.htmlBody,
          nome: opcoesEnvio && opcoesEnvio.name,
          respostaPara: opcoesEnvio && opcoesEnvio.replyTo,
          inline: opcoesEnvio && opcoesEnvio.inlineImages,
        });
      },
    },

    MailApp: {
      getRemainingDailyQuota: () => ambiente.cotas,
    },
    ScriptApp: {
      newTrigger: (funcao) => ({
        timeBased: () => ({
          at: (data) => ({
            create: () => {
              const gatilho = {
                getUniqueId: () => 'gatilho-' + (++contadorGatilho),
                getHandlerFunction: () => funcao,
                getData: () => data,
              };
              ambiente.gatilhos.push(gatilho);
              return gatilho;
            },
          }),
        }),
      }),
      getProjectTriggers: () => ambiente.gatilhos.slice(),
      deleteTrigger: (gatilho) => {
        const indice = ambiente.gatilhos.indexOf(gatilho);
        if (indice >= 0) ambiente.gatilhos.splice(indice, 1);
      },
      TriggerSource: { CLOCK: 'CLOCK' },
    },
    Session: {
      getActiveUser: () => ({ getEmail: () => ambiente.conta }),
      getScriptTimeZone: () => ambiente.fuso,
    },
    LockService: {
      getScriptLock: () => ({
        tryLock: () => true,
        releaseLock: () => {},
      }),
    },
    Utilities: {
      sleep: () => {},
    },
    console: {
      log: (...args) => ambiente.logs.push(args.join(' ')),
    },
  };

  const contexto = vm.createContext(Object.assign({}, servicos, {
    Date,
    Math,
    JSON,
    String,
    Number,
    Object,
    Array,
    RegExp,
    console: servicos.console,
  }));

  vm.runInContext(fs.readFileSync(ARQUIVO_CODIGO, 'utf8'), contexto, {
    filename: 'Codigo.gs',
  });

  return { contexto, ambiente };
}

function executarNoContexto(contexto, codigo) {
  return vm.runInContext(codigo, contexto);
}

// ---------------------------------------------------------------------------
// Mini framework de testes
// ---------------------------------------------------------------------------

let passaram = 0;
let falharam = 0;
const falhas = [];

function teste(nome, fn) {
  try {
    fn();
    passaram++;
    console.log('  ok   ' + nome);
  } catch (erro) {
    falharam++;
    falhas.push(nome + ' — ' + erro.message);
    console.log('  FALHA ' + nome + '\n         ' + erro.message);
  }
}

function igualdade(atual, esperado, mensagem) {
  const a = JSON.stringify(atual);
  const b = JSON.stringify(esperado);
  if (a !== b) {
    throw new Error((mensagem || 'esperado diferente') + '\n         esperado: ' + b + '\n         obtido:  ' + a);
  }
}

function contem(texto, pedaco, mensagem) {
  if (String(texto).indexOf(pedaco) === -1) {
    throw new Error((mensagem || 'texto não contém') + ' "' + pedaco + '"');
  }
}

function verdadeiro(valor, mensagem) {
  if (!valor) throw new Error(mensagem || 'esperado verdadeiro');
}

// ---------------------------------------------------------------------------
// Cenários
// ---------------------------------------------------------------------------

const CABECALHO = ['Nome', 'E-mail', 'Instituição', 'Status', 'Data envio', 'Erro'];

function planilhaCom(linhas) {
  return new PlanilhaFalsa('Parceiros DIOAC', [
    new AbaFalsa('Parceiros', [CABECALHO].concat(linhas)),
  ]);
}

console.log('\nEnvio de Natal — testes do Codigo.gs\n');

teste('reconhece cabeçalhos com acento e maiúsculas', () => {
  const { contexto } = criarAmbiente({ planilha: planilhaCom([]) });
  const mapa = executarNoContexto(contexto, 'mapearColunas_(obterPlanilha_().getSheetByName("Parceiros"))');
  igualdade(mapa, { nome: 1, email: 2, instituicao: 3, status: 4, data: 5, erro: 6 });
});

teste('reconhece cabeçalhos alternativos ("Parceiro", "Endereço de e-mail")', () => {
  const planilha = new PlanilhaFalsa('X', [
    new AbaFalsa('Parceiros', [['Parceiro', 'Endereço de e-mail', 'Órgão']]),
  ]);
  const { contexto } = criarAmbiente({ planilha });
  const mapa = executarNoContexto(contexto, 'mapearColunas_(obterPlanilha_().getSheetByName("Parceiros"))');
  igualdade(mapa, { nome: 1, email: 2, instituicao: 3 });
});

teste('simulação não envia nada e conta os pendentes', () => {
  const planilha = planilhaCom([
    ['Ana Souza', 'ana@exemplo.br', 'Instituto A'],
    ['Bruno Lima', 'bruno@exemplo.br', 'Instituto B'],
    ['Carlos Melo', 'carlos@exemplo.br', '', 'ENVIADO'],
  ]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  executarNoContexto(contexto, 'CONFIG.SO_TESTE = true; enviarMensagemNatal();');
  igualdade(ambiente.enviados.length, 0, 'nenhum e-mail deve ser enviado em simulação');
  const resumo = executarNoContexto(contexto, 'executarEnvio_({dryRun:true})');
  igualdade(resumo.simulados, 2, 'dois parceiros seriam enviados');
  igualdade(resumo.jaEnviados, 1, 'um já estava enviado');
});

teste('envio real personaliza, marca a planilha e grava histórico', () => {
  const planilha = planilhaCom([
    ['Ana Souza', 'ana@exemplo.br', 'Instituto A'],
    ['Bruno Lima', 'bruno@exemplo.br', ''],
  ]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  executarNoContexto(contexto, 'CONFIG.SO_TESTE = false; enviarMensagemNatal();');

  igualdade(ambiente.enviados.length, 2, 'dois e-mails enviados');

  const ana = ambiente.enviados[0];
  igualdade(ana.para, 'ana@exemplo.br');
  contem(ana.corpo, 'Olá, Ana,', 'saudação com o primeiro nome');
  contem(ana.corpo, 'a todos da Instituto A', 'instituição na mensagem');
  contem(ana.corpo, 'dioac.proen@ufma.br', 'assinatura com o e-mail da DIOAC');
  igualdade(ana.nome, 'DIOAC · PROEN/UFMA');
  igualdade(ana.respostaPara, 'dioac.proen@ufma.br');
  verdadeiro(ana.html.indexOf('<p') >= 0, 'versão HTML gerada');

  const bruno = ambiente.enviados[1];
  contem(bruno.corpo, 'a todos da sua equipe', 'sem instituição, usa "sua equipe"');

  const aba = planilha.getSheetByName('Parceiros');
  igualdade(aba.valor(2, 4), 'ENVIADO', 'status do primeiro gravado');
  igualdade(aba.valor(3, 4), 'ENVIADO', 'status do segundo gravado');

  const historico = planilha.getSheetByName('Historico');
  verdadeiro(historico, 'aba de histórico criada');
  igualdade(historico.getLastRow(), 3, 'cabeçalho + 2 registros');
  igualdade(historico.valor(2, 2), 'Ana Souza');
  igualdade(historico.valor(3, 5), 'ENVIADO');
});

teste('não reenvia para quem já recebeu', () => {
  const planilha = planilhaCom([
    ['Ana Souza', 'ana@exemplo.br', 'Instituto A', 'ENVIADO'],
  ]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  executarNoContexto(contexto, 'CONFIG.SO_TESTE = false; enviarMensagemNatal();');
  igualdade(ambiente.enviados.length, 0, 'nada enviado');
});

teste('e-mail inválido é marcado como ERRO e não é enviado', () => {
  const planilha = planilhaCom([
    ['Ana Souza', 'ana-at-exemplo', 'Instituto A'],
    ['Bruno Lima', 'bruno@exemplo.br', 'Instituto B'],
  ]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  const resumo = executarNoContexto(contexto, 'executarEnvio_({dryRun:false})');
  igualdade(ambiente.enviados.length, 1, 'só o válido foi enviado');
  igualdade(resumo.emailInvalido, 1);
  const aba = planilha.getSheetByName('Parceiros');
  igualdade(aba.valor(2, 4), 'ERRO');
  contem(aba.valor(2, 6), 'inválido', 'motivo registrado');
});

teste('e-mail repetido na lista é ignorado na segunda ocorrência', () => {
  const planilha = planilhaCom([
    ['Ana Souza', 'ana@exemplo.br', 'Instituto A'],
    ['Ana Souza (cópia)', 'ANA@exemplo.br', 'Instituto A'],
  ]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  const resumo = executarNoContexto(contexto, 'executarEnvio_({dryRun:false})');
  igualdade(ambiente.enviados.length, 1, 'só um envio');
  igualdade(resumo.duplicados, 1);
  igualdade(planilha.getSheetByName('Parceiros').valor(3, 4), 'IGNORADO');
});

teste('falha de envio de um parceiro não interrompe os demais', () => {
  const planilha = planilhaCom([
    ['Ana Souza', 'ana@exemplo.br', 'Instituto A'],
    ['Bruno Lima', 'bruno@exemplo.br', 'Instituto B'],
  ]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  // Faz o primeiro envio falhar, mantendo o registro dos demais.
  executarNoContexto(contexto, [
    'GmailApp.__envioOriginal = GmailApp.sendEmail;',
    'GmailApp.sendEmail = function (para, assunto, corpo, opcoes) {',
    '  if (para === "ana@exemplo.br") throw new Error("cota excedida");',
    '  GmailApp.__envioOriginal(para, assunto, corpo, opcoes);',
    '};',
  ].join('\n'));
  const resumo = executarNoContexto(contexto, 'executarEnvio_({dryRun:false})');
  igualdade(resumo.erros, 1, 'um erro registrado');
  igualdade(resumo.enviados, 1, 'o segundo foi enviado');
  igualdade(planilha.getSheetByName('Parceiros').valor(2, 4), 'ERRO');
  igualdade(planilha.getSheetByName('Parceiros').valor(3, 4), 'ENVIADO');
});

teste('cabeçalho ausente gera mensagem de erro clara', () => {
  const planilha = new PlanilhaFalsa('X', [
    new AbaFalsa('Parceiros', [['Nome', 'Telefone'], ['Ana', '99999']]),
  ]);
  const { contexto } = criarAmbiente({ planilha });
  let mensagem = '';
  try {
    executarNoContexto(contexto, 'executarEnvio_({dryRun:true})');
  } catch (erro) {
    mensagem = erro.message;
  }
  contem(mensagem, 'Não reconheci as colunas', 'erro explicativo');
});

teste('agendamento cria o gatilho para 24/12/2026 19h e substitui o anterior', () => {
  const { contexto, ambiente } = criarAmbiente({ planilha: planilhaCom([]) });
  executarNoContexto(contexto, 'criarGatilho(); criarGatilho();');
  igualdade(ambiente.gatilhos.length, 1, 'só um gatilho após criar duas vezes');
  const data = ambiente.gatilhos[0].getData();
  igualdade(
    [data.getFullYear(), data.getMonth() + 1, data.getDate(), data.getHours(), data.getMinutes()],
    [2026, 12, 24, 19, 0]
  );
});

teste('agendamento recusa data no passado', () => {
  const { contexto } = criarAmbiente({ planilha: planilhaCom([]) });
  let mensagem = '';
  try {
    executarNoContexto(contexto, 'CONFIG.DATA_ENVIO = {ano: 2020, mes: 12, dia: 24, hora: 19, minuto: 0}; criarGatilho();');
  } catch (erro) {
    mensagem = erro.message;
  }
  contem(mensagem, 'já passou');
});

teste('diagnóstico avisa quando o fuso não é America/Fortaleza', () => {
  const { contexto } = criarAmbiente({ planilha: planilhaCom([]), fuso: 'America/Sao_Paulo' });
  const info = executarNoContexto(contexto, 'verificarConfiguracao()');
  contem(info.avisoFuso, 'America/Fortaleza');
});

teste('diagnóstico avisa quando a conta logada não é a da DIOAC', () => {
  const { contexto } = criarAmbiente({ planilha: planilhaCom([]), conta: 'pessoa@gmail.com' });
  const info = executarNoContexto(contexto, 'verificarConfiguracao()');
  contem(info.aviso, 'dioac.proen@ufma.br');
});

teste('lê exportação do Google Contacts (First Name + Last Name + E-mail 1 - Value)', () => {
  const cabecalho = [
    'First Name', 'Middle Name', 'Last Name', 'Phonetic First Name', 'Phonetic Middle Name',
    'Phonetic Last Name', 'Name Prefix', 'Name Suffix', 'Nickname', 'File As',
    'Organization Name', 'Organization Title', 'Organization Department', 'Birthday',
    'Notes', 'Photo', 'Labels', 'E-mail 1 - Label', 'E-mail 1 - Value',
    'E-mail 2 - Label', 'E-mail 2 - Value', 'Phone 1 - Label', 'Phone 1 - Value',
  ];
  const linha = new Array(23).fill('');
  linha[0] = 'Fulano';
  linha[2] = 'de Tal';
  linha[10] = 'Instituto Exemplo';
  linha[17] = 'Trabalho';
  linha[18] = 'fulano@exemplo.br';

  const planilha = new PlanilhaFalsa('Contatos', [
    new AbaFalsa('Parceiros', [cabecalho, linha]),
  ]);
  const { contexto, ambiente } = criarAmbiente({ planilha });

  const parceiros = executarNoContexto(contexto, 'lerParceiros_()');
  igualdade(parceiros.length, 1);
  igualdade(parceiros[0].nome, 'Fulano de Tal', 'nome composto de duas colunas');
  igualdade(parceiros[0].email, 'fulano@exemplo.br');
  igualdade(parceiros[0].instituicao, 'Instituto Exemplo', 'instituição vinda de Organization Name');

  executarNoContexto(contexto, 'CONFIG.SO_TESTE = false; enviarMensagemNatal();');
  contem(ambiente.enviados[0].html, 'Olá, Fulano,', 'saudação com o primeiro nome');
});

teste('Google Contacts sem sobrenome ainda funciona', () => {
  const planilha = new PlanilhaFalsa('Contatos', [
    new AbaFalsa('Parceiros', [
      ['First Name', 'Last Name', 'E-mail 1 - Value'],
      ['Fulano', '', 'fulano@exemplo.br'],
    ]),
  ]);
  const { contexto } = criarAmbiente({ planilha });
  const parceiros = executarNoContexto(contexto, 'lerParceiros_()');
  igualdade(parceiros[0].nome, 'Fulano');
});

teste('usa a única aba quando o nome configurado não existe', () => {
  const planilha = new PlanilhaFalsa('Contatos', [
    new AbaFalsa('Sheet1', [CABECALHO, ['Ana Souza', 'ana@exemplo.br', 'Instituto A']]),
  ]);
  const { contexto } = criarAmbiente({ planilha });
  const parceiros = executarNoContexto(contexto, 'lerParceiros_()');
  igualdade(parceiros.length, 1, 'leu a aba Sheet1 mesmo com ABA_PARCEIROS = Parceiros');
  igualdade(parceiros[0].nome, 'Ana Souza');
});

teste('com várias abas e nenhuma com o nome, o erro lista as abas', () => {
  const planilha = new PlanilhaFalsa('Contatos', [
    new AbaFalsa('Painel', [['x']]),
    new AbaFalsa('Contatos', [CABECALHO]),
  ]);
  const { contexto } = criarAmbiente({ planilha });
  let mensagem = '';
  try {
    executarNoContexto(contexto, 'lerParceiros_()');
  } catch (erro) {
    mensagem = erro.message;
  }
  contem(mensagem, 'Painel', 'nome das abas disponíveis no erro');
  contem(mensagem, 'ABA_PARCEIROS', 'diz o que ajustar');
});

teste('diagnóstico informa contagem de pendentes e cota', () => {
  const planilha = planilhaCom([
    ['Ana Souza', 'ana@exemplo.br', 'Instituto A'],
    ['Bruno Lima', 'bruno@exemplo.br', 'Instituto B', 'ENVIADO'],
  ]);
  const { contexto } = criarAmbiente({ planilha });
  const info = executarNoContexto(contexto, 'verificarConfiguracao()');
  igualdade(info.totalDeLinhas, 2);
  igualdade(info.pendentes, 1);
  igualdade(info.cotasRestantesHoje, 1500);
  igualdade(info.planilha, 'Parceiros DIOAC');
});

teste('versão HTML escapa caracteres e mantém o texto', () => {
  const { contexto } = criarAmbiente({ planilha: planilhaCom([]) });
  // Nome completo (sem cortar no primeiro nome) para exercitar o escape do "&".
  executarNoContexto(contexto, 'CONFIG.PRIMEIRO_NOME = false');
  const html = executarNoContexto(contexto, 'montarMensagem_({nome:"Ana & Cia", instituicao:"<b>Org</b>"}).html');
  contem(html, 'Olá, Ana', 'primeiro nome no HTML');
  verdadeiro(html.indexOf('&amp;') >= 0, 'e comercial escapado');
  verdadeiro(html.indexOf('&lt;b&gt;') >= 0, 'tags escapadas');
});

teste('teste controlado envia uma vez com assunto marcado', () => {
  const { contexto, ambiente } = criarAmbiente({ planilha: planilhaCom([]) });
  executarNoContexto(contexto, 'CONFIG.EMAIL_TESTE = "eu@ufma.br"; testarEnvio();');
  igualdade(ambiente.enviados.length, 1);
  igualdade(ambiente.enviados[0].para, 'eu@ufma.br');
  contem(ambiente.enviados[0].assunto, '[TESTE]');
});

teste('cartão é desenhado no corpo do e-mail, sem imagem externa', () => {
  const planilha = planilhaCom([['Ana Souza', 'ana@exemplo.br', 'Instituto A']]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  executarNoContexto(contexto, 'CONFIG.SO_TESTE = false; enviarMensagemNatal();');

  igualdade(ambiente.enviados.length, 1);
  const envio = ambiente.enviados[0];
  contem(envio.html, '#8D0333', 'fundo vinho do tema');
  contem(envio.html, '#D4B277', 'moldura dourada');
  contem(envio.html, '>60<', 'emblema 60 anos');
  contem(envio.html, 'Feliz Natal', 'título do cartão');
  contem(envio.html, 'SEMPRE MAIS', 'lema do emblema');
  contem(envio.html, 'NATAL 2026', 'rodapé');
  verdadeiro(envio.html.indexOf('cid:') === -1, 'sem imagem externa');
  verdadeiro(!envio.inline, 'sem inlineImages');
  verdadeiro(envio.html.indexOf('<table') >= 0, 'cartão em tabela (compatível com e-mail)');
});

teste('cartão personaliza a saudação e a mensagem', () => {
  const planilha = planilhaCom([['Ana Souza', 'ana@exemplo.br', 'Instituto A']]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  executarNoContexto(contexto, 'CONFIG.SO_TESTE = false; enviarMensagemNatal();');
  const envio = ambiente.enviados[0];
  contem(envio.html, 'Olá, Ana,', 'saudação com o primeiro nome');
  contem(envio.html, 'a todos da Instituto A', 'instituição na mensagem');
  contem(envio.html, 'dioac.proen@ufma.br', 'assinatura com o e-mail da DIOAC');
  contem(envio.corpo, 'Olá, Ana,', 'texto simples também personalizado');
});

teste('tema do cartão muda as cores', () => {
  const planilha = planilhaCom([['Ana Souza', 'ana@exemplo.br', '']]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  executarNoContexto(contexto, 'CONFIG.CARTAO_TEMA = "creme"; CONFIG.SO_TESTE = false; enviarMensagemNatal();');
  const envio = ambiente.enviados[0];
  contem(envio.html, '#F4ECE0', 'fundo creme');
  contem(envio.html, '#8D0333', 'destaque vinho');
  verdadeiro(envio.html.indexOf('background-color:#8D0333') === -1, 'não usa o fundo vinho do tema padrão');
});

teste('cartão desligado envia só o texto', () => {
  const planilha = planilhaCom([['Ana Souza', 'ana@exemplo.br', 'Instituto A']]);
  const { contexto, ambiente } = criarAmbiente({ planilha });
  executarNoContexto(contexto, 'CONFIG.CARTAO_ATIVO = false; CONFIG.SO_TESTE = false; enviarMensagemNatal();');
  const envio = ambiente.enviados[0];
  verdadeiro(envio.html.indexOf('<table') === -1, 'sem cartão em tabela');
  contem(envio.html, 'Olá, Ana,', 'mensagem em texto');
  verdadeiro(envio.corpo.indexOf('SEMPRE MAIS') === -1, 'texto sem emblema do cartão');
});

teste('diagnóstico informa as configurações do cartão', () => {
  const { contexto } = criarAmbiente({ planilha: planilhaCom([]) });
  const info = executarNoContexto(contexto, 'verificarConfiguracao()');
  igualdade(info.cartao, { ativo: true, tema: 'vinho', larguraPx: 600 });
});

teste('limite por execução é respeitado', () => {
  const linhas = [];
  for (let i = 0; i < 5; i++) linhas.push(['Pessoa ' + i, 'p' + i + '@exemplo.br', 'Org']);
  const { contexto, ambiente } = criarAmbiente({ planilha: planilhaCom(linhas) });
  const resumo = executarNoContexto(contexto, 'executarEnvio_({dryRun:false, limite:2})');
  igualdade(ambiente.enviados.length, 2);
  igualdade(resumo.enviados, 2);
});

// ---------------------------------------------------------------------------

console.log('\n' + passaram + ' teste(s) aprovado(s), ' + falharam + ' com falha.\n');
if (falharam > 0) {
  falhas.forEach((f) => console.log(' - ' + f));
  process.exit(1);
}
