/**
 * Envio automático de mensagem de Natal — DIOAC / PROEN / UFMA
 *
 * Um único arquivo, sem dependência externa: o cartão de Natal é desenhado
 * aqui mesmo, em HTML, dentro do corpo do e-mail. Não há imagem anexa, não há
 * arquivo no Drive, não há senha guardada em lugar nenhum.
 *
 * O que este script faz
 *   1. Lê a lista de parceiros em uma planilha do Google (nome, e-mail, instituição).
 *   2. Monta o cartão de Natal em HTML, personalizado para cada parceiro.
 *   3. Envia um e-mail individual para cada parceiro pendente.
 *   4. Marca na planilha quem recebeu, para não enviar duas vezes.
 *   5. Grava um histórico dos envios em uma aba separada.
 *   6. Pode ser agendado para 24/12 às 19h (no fuso horário do script).
 *
 * Passo a passo de instalação: veja o README.md desta pasta.
 *
 * IMPORTANTE: este script precisa ser criado estando logado na conta
 * dioac.proen@ufma.br, porque é ela quem envia os e-mails.
 */

// ==========================================================================
// 1. CONFIGURAÇÃO — é aqui que você ajusta as coisas
// ==========================================================================

const CONFIG = {
  // Link (URL) ou ID da planilha com os parceiros.
  // Deixe '' (vazio) quando o script foi criado DENTRO da planilha:
  //   na planilha, use Extensões > Apps Script.
  PLANILHA_ID: '',

  // Nome da aba que contém a lista de parceiros.
  ABA_PARCEIROS: 'Parceiros',

  // Nome da aba de histórico (o script cria sozinho se não existir).
  ABA_HISTORICO: 'Historico',

  // Conta que deve enviar. O script avisa se você estiver logado com outra.
  CONTA_REMETENTE: 'dioac.proen@ufma.br',

  // Nome que aparece como remetente na caixa de entrada do parceiro.
  NOME_REMETENTE: 'DIOAC · PROEN/UFMA',

  // Data e hora do envio agendado. O mês é 1 a 12 (aqui: 12 = dezembro).
  DATA_ENVIO: { ano: 2026, mes: 12, dia: 24, hora: 19, minuto: 0 },

  // true = só simula: mostra o que seria enviado e não envia nada.
  // Troque para false depois de conferir a simulação.
  SO_TESTE: true,

  // Usar só o primeiro nome na saudação. false = usar o nome completo.
  PRIMEIRO_NOME: true,

  // E-mail que recebe o teste controlado. Vazio = usa a conta logada.
  EMAIL_TESTE: '',

  // E-mail que recebe o resumo do envio. Vazio = ninguém recebe resumo.
  EMAIL_RESUMO: '',

  // Pausa entre um envio e outro, em milissegundos (evita bloqueio por excesso).
  PAUSA_ENTRE_ENVIOS_MS: 1200,

  // Limite de envios por execução. Proteção caso a lista esteja errada.
  LIMITE_POR_EXECUCAO: 400,

  // ------------------------------------------------------------------------
  // O CARTÃO — desenhado em HTML, dentro do próprio e-mail
  // ------------------------------------------------------------------------

  // false = envia só o texto, sem o cartão desenhado.
  CARTAO_ATIVO: true,

  // Tema de cores: 'vinho', 'creme' ou 'noite'.
  CARTAO_TEMA: 'vinho',

  // Largura máxima do cartão no e-mail, em pixels.
  CARTAO_LARGURA_PX: 600,

  // Emblema dos 60 anos da UFMA (vai no topo do cartão).
  CARTAO_EMBLEMA: '60',
  CARTAO_EMBLEMA_FAIXA: '1966 · ANOS · 2026',
  CARTAO_EMBLEMA_LEMA: 'SEMPRE MAIS',

  // Cabeçalho, título e subtítulo do cartão.
  CARTAO_CABECALHO: 'UFMA · PRÓ-REITORIA DE ENSINO (PROEN)',
  CARTAO_TITULO: 'Feliz Natal',
  CARTAO_SUBTITULO: 'E UM EXCELENTE 2027!',

  // Assunto do e-mail.
  ASSUNTO: 'Feliz Natal — DIOAC · PROEN/UFMA',

  // Saudação. {nome} é trocado pelo nome de cada parceiro.
  SAUDACAO: 'Olá, {nome},',

  // Corpo da mensagem: um parágrafo por linha, linha em branco entre eles.
  // {nome} e {instituicao} são trocados pelos dados de cada parceiro.
  // Se a instituição estiver vazia, o texto usa "sua equipe".
  MENSAGEM: [
    'Nesta véspera de Natal, a equipe da DIOAC deseja a você e a todos da {instituicao} um Feliz Natal — de paz, com saúde e com tempo para estar junto de quem você ama.',
    'Agradecemos a parceria ao longo de 2026. Cada conversa, cada encaminhamento e cada trabalho conjunto ajudaram a gente a cuidar melhor do calendário, dos processos e dos serviços acadêmicos que chegam aos estudantes da UFMA.',
    'Que 2027 venha com boas causas e parcerias ainda melhores.',
  ].join('\n\n'),

  // Despedida e assinatura (a assinatura aceita quebra de linha com \n).
  DESPEDIDA: 'Com gratidão e estima,',
  ASSINATURA: [
    'Equipe da Diretoria de Integração,',
    'Organização e Gestão Acadêmica (DIOAC)',
    'Pró-Reitoria de Ensino (PROEN) · Universidade Federal do Maranhão',
    '(98) 3272-8737 · dioac.proen@ufma.br',
  ].join('\n'),

  // Rodapé do cartão.
  RODAPE: 'SÃO LUÍS — MA · NATAL 2026',
};

// Cores do cartão, derivadas do Manual de Identidade Visual da UFMA.
// Vinho #8D0333, vinho escuro #5A021F, dourado #D4B277, creme #F4ECE0.
const TEMAS_CARTAO = {
  vinho: {
    fundo: '#8D0333',
    borda: '#D4B277',
    destaque: '#D4B277',
    texto: '#FFFFFF',
    textoSuave: '#F4ECE0',
    divisor: '#D4B277',
  },
  creme: {
    fundo: '#F4ECE0',
    borda: '#8D0333',
    destaque: '#8D0333',
    texto: '#361B23',
    textoSuave: '#5B3340',
    divisor: '#B6883A',
  },
  noite: {
    fundo: '#065A57',
    borda: '#D4B277',
    destaque: '#FEC84D',
    texto: '#FFFFFF',
    textoSuave: '#F4ECE0',
    divisor: '#D4B277',
  },
};

// Nomes de cabeçalho aceitos em cada coluna da planilha.
// O script procura esses nomes na linha 1 (ignora maiúsculas e acentos).
// Aceita tanto uma planilha montada à mão (Nome / E-mail / Instituição) quanto
// a exportação do Google Contacts (First Name / Last Name / E-mail 1 - Value),
// que é o formato que o contatos.google.com gera.
const ALIAS_COLUNAS = {
  nome: ['nome', 'nome do parceiro', 'parceiro', 'contato', 'nome completo', 'nome do contato'],
  // Exportação do Google Contacts traz o nome dividido em duas colunas.
  nomeProprio: ['first name', 'nome proprio', 'primeiro nome', 'given name'],
  sobrenome: ['last name', 'sobrenome', 'family name', 'surname'],
  nomeArquivo: ['file as', 'nome para arquivo'],
  email: ['email', 'e mail', 'email do parceiro', 'endereco de email', 'endereco eletronico',
    'correio', 'e mail 1 value', 'email 1 value', 'e mail value', 'email address'],
  instituicao: ['instituicao', 'orgao', 'empresa', 'unidade', 'lotacao', 'instituicao ou orgao',
    'organization name', 'organizacao', 'company'],
  status: ['status', 'situacao', 'status do envio', 'situacao do envio'],
  data: ['data envio', 'data do envio', 'data de envio', 'enviado em'],
  erro: ['erro', 'mensagem de erro', 'observacao', 'falha'],
};

// ==========================================================================
// 2. FUNÇÕES QUE VOCÊ CHAMA PELO MENU DO APPS SCRIPT
// ==========================================================================

/**
 * Diagnóstico: mostra a conta, o fuso horário, a planilha encontrada,
 * as colunas reconhecidas, quantos parceiros estão pendentes, a cota de envio
 * e as configurações do cartão. Rode esta função primeiro.
 */
function verificarConfiguracao() {
  const info = {
    contaLogada: contaAtual_(),
    fusoDoScript: fusoDoScript_(),
    modoTeste: CONFIG.SO_TESTE,
    cotasRestantesHoje: cotasRestantes_(),
    cartao: {
      ativo: CONFIG.CARTAO_ATIVO,
      tema: CONFIG.CARTAO_TEMA,
      larguraPx: CONFIG.CARTAO_LARGURA_PX,
    },
  };

  try {
    const planilha = obterPlanilha_();
    info.planilha = planilha.getName();
    info.urlPlanilha = planilha.getUrl();
    const aba = obterAbaDeParceiros_(planilha);
    info.abaEncontrada = aba ? aba.getName() : '(não encontrada)';
    if (aba) {
      const mapa = mapearColunas_(aba);
      info.colunasReconhecidas = mapa;
      const parceiros = lerParceiros_();
      info.totalDeLinhas = parceiros.length;
      info.pendentes = parceiros.filter(function (p) { return p.status !== 'enviado'; }).length;
      info.semEmailValido = parceiros.filter(function (p) { return !emailValido_(p.email); }).length;
    }
  } catch (erro) {
    info.erro = String(erro && erro.message ? erro.message : erro);
  }

  if (CONFIG.CARTAO_ATIVO && !TEMAS_CARTAO[CONFIG.CARTAO_TEMA]) {
    info.avisoCartao = 'Tema "' + CONFIG.CARTAO_TEMA + '" não existe. Use: ' +
      Object.keys(TEMAS_CARTAO).join(', ') + '.';
  }
  if (CONFIG.CONTA_REMETENTE && info.contaLogada &&
      info.contaLogada.toLowerCase() !== CONFIG.CONTA_REMETENTE.toLowerCase()) {
    info.aviso = 'Você está logado como ' + info.contaLogada +
      ', mas o envio deve sair de ' + CONFIG.CONTA_REMETENTE + '.';
  }
  if (info.fusoDoScript && info.fusoDoScript !== 'America/Fortaleza') {
    info.avisoFuso = 'O fuso do script é ' + info.fusoDoScript +
      '. Para 19h no Maranhão, use America/Fortaleza (Configurações do projeto > Fuso horário).';
  }

  console.log(JSON.stringify(info, null, 2));
  return info;
}

/**
 * Teste controlado: envia o cartão UMA vez, para você mesmo (ou para o e-mail
 * de CONFIG.EMAIL_TESTE, se definido), com o assunto marcado como [TESTE].
 * Não altera o status da planilha.
 */
function testarEnvio() {
  const destino = (CONFIG.EMAIL_TESTE || contaAtual_() || CONFIG.CONTA_REMETENTE);
  if (!emailValido_(destino)) {
    throw new Error('Não sei para quem enviar o teste. Defina CONFIG.EMAIL_TESTE.');
  }
  const modelo = { nome: CONFIG.NOME_TESTE || 'Parceiro(a)', instituicao: CONFIG.INSTITUICAO_TESTE || '' };
  const montada = montarMensagem_(modelo);
  GmailApp.sendEmail(destino, '[TESTE] ' + montada.assunto, montada.texto, opcoesDeEnvio_(montada));
  console.log('Teste enviado para ' + destino + '. Confira a caixa de entrada (e o spam).');
}

/**
 * Envia o cartão de Natal para todos os parceiros pendentes.
 * É esta função que o agendamento chama no dia 24/12 às 19h.
 */
function enviarMensagemNatal() {
  const trava = LockService.getScriptLock();
  if (!trava.tryLock(30000)) {
    console.log('Já existe um envio em andamento. Saindo sem fazer nada.');
    return;
  }
  try {
    const resumo = executarEnvio_({ dryRun: CONFIG.SO_TESTE });
    console.log(resumoTexto_(resumo));
    if (CONFIG.EMAIL_RESUMO && !CONFIG.SO_TESTE) {
      enviarResumo_(resumo);
    }
  } finally {
    trava.releaseLock();
  }
}

/**
 * Agenda o envio para a data e a hora de CONFIG.DATA_ENVIO.
 * Se já existir um agendamento para esta função, ele é substituído.
 */
function criarGatilho() {
  removerGatilhosDaFuncao_('enviarMensagemNatal');
  const d = CONFIG.DATA_ENVIO;
  const quando = new Date(d.ano, d.mes - 1, d.dia, d.hora, d.minuto, 0);
  if (quando.getTime() < Date.now()) {
    throw new Error('A data ' + quando + ' já passou. Ajuste CONFIG.DATA_ENVIO.');
  }
  const gatilho = ScriptApp.newTrigger('enviarMensagemNatal').timeBased().at(quando).create();
  console.log('Agendado para ' + quando + ' (fuso do script: ' + fusoDoScript_() + ').');
  console.log('Se SO_TESTE estiver true, o agendamento só vai simular. Troque para false antes.');
  return gatilho.getUniqueId();
}

/** Lista os agendamentos deste projeto. */
function listarGatilhos() {
  const lista = ScriptApp.getProjectTriggers().map(function (g) {
    return {
      funcao: g.getHandlerFunction(),
      tipo: String(g.getEventType()),
      quando: g.getTriggerSource() === ScriptApp.TriggerSource.CLOCK
        ? '(data/hora definida na criação)' : '(outro)',
      id: g.getUniqueId(),
    };
  });
  console.log(JSON.stringify(lista, null, 2));
  return lista;
}

/** Remove todos os agendamentos da função de envio (útil para cancelar). */
function removerGatilhos() {
  const removidos = removerGatilhosDaFuncao_('enviarMensagemNatal');
  console.log('Agendamentos removidos: ' + removidos);
  return removidos;
}

// ==========================================================================
// 3. MOTOR DE ENVIO
// ==========================================================================

/**
 * Executa o envio. dryRun = true simula sem enviar nada.
 * Retorna um resumo com os números do que aconteceu.
 */
function executarEnvio_(opcoes) {
  const opt = opcoes || {};
  const dryRun = !!opt.dryRun;
  const limite = opt.limite || CONFIG.LIMITE_POR_EXECUCAO;

  const planilha = obterPlanilha_();
  const aba = obterAbaDeParceiros_(planilha);
  if (!aba) {
    throw new Error('A planilha não tem nenhuma aba.');
  }
  const mapa = mapearColunas_(aba);
  if (!temColunasDeContato_(mapa)) {
    throw new Error(erroDeCabecalho_(aba.getName()));
  }

  const parceiros = lerParceiros_();
  const resumo = {
    simulacao: dryRun,
    inicio: new Date(),
    totalDeLinhas: parceiros.length,
    enviados: 0,
    simulados: 0,
    jaEnviados: 0,
    duplicados: 0,
    emailInvalido: 0,
    erros: 0,
    historico: [],
  };
  const jaVistos = {};

  for (let i = 0; i < parceiros.length; i++) {
    const p = parceiros[i];
    const processados = resumo.enviados + resumo.simulados;

    if (processados >= limite) {
      console.log('Limite de ' + limite + ' envios por execução atingido. Restante fica para a próxima.');
      break;
    }
    if (p.status === 'enviado') {
      resumo.jaEnviados++;
      continue;
    }
    if (!p.nome && !p.email) {
      continue; // linha em branco no meio da lista
    }
    if (!emailValido_(p.email)) {
      resumo.emailInvalido++;
      if (!dryRun) {
        registrarEnvio_(aba, mapa, p.linha, 'ERRO', 'E-mail inválido ou vazio: "' + p.email + '"');
      }
      console.log('[inválido] linha ' + p.linha + ': ' + p.nome + ' <' + p.email + '>');
      continue;
    }
    const chave = p.email.toLowerCase();
    if (jaVistos[chave]) {
      resumo.duplicados++;
      if (!dryRun) {
        registrarEnvio_(aba, mapa, p.linha, 'IGNORADO', 'E-mail repetido na lista (já usado na linha anterior).');
      }
      continue;
    }
    jaVistos[chave] = true;

    const montada = montarMensagem_(p);
    if (dryRun) {
      resumo.simulados++;
      console.log('[simulação] para ' + p.email + ' — assunto: ' + montada.assunto +
        ' — linha ' + p.linha);
      continue;
    }

    try {
      GmailApp.sendEmail(p.email, montada.assunto, montada.texto, opcoesDeEnvio_(montada));
      registrarEnvio_(aba, mapa, p.linha, 'ENVIADO', '');
      resumo.enviados++;
      resumo.historico.push([new Date(), p.nome, p.email, p.instituicao, 'ENVIADO', '']);
      Utilities.sleep(CONFIG.PAUSA_ENTRE_ENVIOS_MS);
    } catch (erro) {
      const detalhe = String(erro && erro.message ? erro.message : erro);
      resumo.erros++;
      registrarEnvio_(aba, mapa, p.linha, 'ERRO', detalhe);
      resumo.historico.push([new Date(), p.nome, p.email, p.instituicao, 'ERRO', detalhe]);
      console.log('[erro] ' + p.email + ': ' + detalhe);
    }
  }

  if (!dryRun) {
    registrarHistorico_(planilha, resumo.historico);
  }
  resumo.fim = new Date();
  return resumo;
}

// ==========================================================================
// 4. O CARTÃO — desenhado em HTML, sem imagem externa
// ==========================================================================

/**
 * Monta o e-mail completo de um parceiro: texto simples + cartão em HTML.
 */
function montarMensagem_(parceiro) {
  const partes = partesDaMensagem_(parceiro);
  return {
    assunto: CONFIG.ASSUNTO,
    texto: CONFIG.CARTAO_ATIVO ? textoDoCartao_(partes) : textoSimples_(partes),
    html: CONFIG.CARTAO_ATIVO ? cartaoHtml_(partes) : textoSimplesHtml_(partes),
  };
}

function opcoesDeEnvio_(montada) {
  return {
    htmlBody: montada.html,
    name: CONFIG.NOME_REMETENTE,
    replyTo: CONFIG.CONTA_REMETENTE,
  };
}

/**
 * Aplica {nome} e {instituicao} na saudação e nos parágrafos.
 */
function partesDaMensagem_(parceiro) {
  const nome = nomeDoParceiro_(parceiro);
  const instituicao = texto_(parceiro.instituicao) || 'sua equipe';
  const substituir = function (texto) {
    return String(texto)
      .replace(/\{nome\}/g, nome)
      .replace(/\{instituicao\}/g, instituicao);
  };
  const corpo = String(CONFIG.MENSAGEM).split(/\n{2,}/)
    .map(function (p) { return substituir(p).trim(); })
    .filter(function (p) { return p.length > 0; });
  return { nome: nome, instituicao: instituicao, saudacao: substituir(CONFIG.SAUDACAO), corpo: corpo };
}

function nomeDoParceiro_(parceiro) {
  const completo = texto_(parceiro.nome);
  if (!completo) return 'parceiro(a)';
  if (!CONFIG.PRIMEIRO_NOME) return completo;
  return completo.split(/\s+/)[0];
}

/**
 * O cartão em HTML: tabela com fundo, moldura dourada, emblema 60 anos,
 * cabeçalho, título, saudação, mensagem, assinatura e rodapé.
 * Só usa estilos inline e fontes do sistema, que é o que sobrevive no Gmail
 * e no Outlook.
 */
function cartaoHtml_(partes) {
  const tema = temaDoCartao_();
  const largura = CONFIG.CARTAO_LARGURA_PX || 600;

  const paragrafos = partes.corpo.map(function (p) {
    return '<p style="margin:0 0 14px 0;font-size:15px;line-height:1.65;color:' + tema.texto + '">' +
      escaparHtml_(p) + '</p>';
  }).join('');

  return '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="' + largura + '" ' +
    'style="width:100%;max-width:' + largura + 'px;margin:0 auto;background-color:' + tema.fundo + ';' +
    'border:2px solid ' + tema.borda + ';border-radius:12px;' +
    "font-family:Montserrat,Arial,Helvetica,sans-serif\">" +
    '<tr>' +
    '<td style="padding:34px 30px;text-align:center">' +
    emblemaHtml_(tema) +
    '<p style="margin:0 0 12px 0;font-size:11px;font-weight:600;letter-spacing:2px;' +
      'text-transform:uppercase;color:' + tema.destaque + '">' + escaparHtml_(CONFIG.CARTAO_CABECALHO) + '</p>' +
    '<h1 style="margin:0 0 6px 0;font-size:34px;line-height:1.15;font-weight:700;color:' + tema.texto + '">' +
      escaparHtml_(CONFIG.CARTAO_TITULO) + '</h1>' +
    '<p style="margin:0 0 22px 0;font-size:13px;font-weight:600;letter-spacing:3px;' +
      'text-transform:uppercase;color:' + tema.destaque + '">' + escaparHtml_(CONFIG.CARTAO_SUBTITULO) + '</p>' +
    divisorHtml_(tema, '65%') +
    '<p style="margin:0 0 16px 0;font-size:16px;font-weight:600;color:' + tema.texto + '">' +
      escaparHtml_(partes.saudacao) + '</p>' +
    paragrafos +
    divisorHtml_(tema, '45%') +
    '<p style="margin:0 0 6px 0;font-size:14px;font-style:italic;color:' + tema.textoSuave + '">' +
      escaparHtml_(CONFIG.DESPEDIDA) + '</p>' +
    '<p style="margin:0 0 18px 0;font-size:14px;font-weight:700;line-height:1.5;color:' + tema.texto + '">' +
      assinaturaHtml_() + '</p>' +
    '<p style="margin:0;font-size:11px;letter-spacing:2px;text-transform:uppercase;color:' + tema.destaque + '">' +
      escaparHtml_(CONFIG.RODAPE) + '</p>' +
    '</td>' +
    '</tr>' +
    '</table>';
}

function emblemaHtml_(tema) {
  return '<p style="margin:0 0 2px 0;font-size:38px;font-weight:800;line-height:1;color:' + tema.destaque + '">' +
      escaparHtml_(CONFIG.CARTAO_EMBLEMA) + '</p>' +
    '<p style="margin:0 0 4px 0;font-size:11px;font-weight:700;letter-spacing:3px;color:' + tema.destaque + '">' +
      escaparHtml_(CONFIG.CARTAO_EMBLEMA_FAIXA) + '</p>' +
    '<p style="margin:0 0 18px 0;font-size:10px;font-weight:600;letter-spacing:2.5px;color:' + tema.textoSuave + '">' +
      escaparHtml_(CONFIG.CARTAO_EMBLEMA_LEMA) + '</p>';
}

function divisorHtml_(tema, largura) {
  // Div em vez de <hr>: o Outlook ignora a largura do hr.
  return '<div style="width:' + largura + ';margin:0 auto 22px auto;' +
    'border-top:1px solid ' + tema.divisor + ';font-size:0;line-height:0">&nbsp;</div>';
}

function assinaturaHtml_() {
  return String(CONFIG.ASSINATURA).split('\n')
    .map(function (linha) { return escaparHtml_(linha.trim()); })
    .filter(function (linha) { return linha.length > 0; })
    .join('<br>');
}

function temaDoCartao_() {
  return TEMAS_CARTAO[CONFIG.CARTAO_TEMA] || TEMAS_CARTAO.vinho;
}

/** Versão em texto simples do cartão (para quem não aceita HTML). */
function textoDoCartao_(partes) {
  return [
    CONFIG.CARTAO_TITULO + ' — ' + CONFIG.CARTAO_SUBTITULO,
    CONFIG.CARTAO_CABECALHO,
    '',
    partes.saudacao,
    '',
    partes.corpo.join('\n\n'),
    '',
    CONFIG.DESPEDIDA,
    CONFIG.ASSINATURA,
    '',
    CONFIG.RODAPE,
  ].join('\n');
}

/** Versão em texto simples sem o cartão. */
function textoSimples_(partes) {
  return [
    partes.saudacao,
    '',
    partes.corpo.join('\n\n'),
    '',
    CONFIG.DESPEDIDA,
    CONFIG.ASSINATURA,
  ].join('\n');
}

/** Versão HTML sem o cartão, para quando CARTAO_ATIVO = false. */
function textoSimplesHtml_(partes) {
  const paragrafos = partes.corpo.map(function (p) {
    return '<p style="margin:0 0 14px 0">' + escaparHtml_(p) + '</p>';
  }).join('');
  return '<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.6;color:#1f2933">' +
    '<p style="margin:0 0 14px 0">' + escaparHtml_(partes.saudacao) + '</p>' +
    paragrafos +
    '<p style="margin:0 0 14px 0">' + escaparHtml_(CONFIG.DESPEDIDA) + '</p>' +
    '<p style="margin:0">' + assinaturaHtml_() + '</p>' +
    '</div>';
}

// ==========================================================================
// 5. APOIO (não precisa mexer aqui)
// ==========================================================================

function obterPlanilha_() {
  if (CONFIG.PLANILHA_ID) {
    return SpreadsheetApp.openById(CONFIG.PLANILHA_ID);
  }
  const ativa = SpreadsheetApp.getActiveSpreadsheet();
  if (!ativa) {
    throw new Error('Este script não está vinculado a uma planilha. ' +
      'Cole o link da planilha em CONFIG.PLANILHA_ID, ou crie o script ' +
      'dentro da própria planilha (Extensões > Apps Script).');
  }
  return ativa;
}

function obterAba_(planilha, nome, criarSeAusente) {
  const aba = planilha.getSheetByName(nome);
  if (aba) return aba;
  if (!criarSeAusente) return null;
  return planilha.insertSheet(nome);
}

/**
 * Aba com a lista de parceiros. Se o nome configurado não existir e a planilha
 * tiver uma única aba, usa essa aba e avisa no log — é o caso de quem importou
 * um .csv e a aba ficou com o nome do arquivo ou "Sheet1".
 */
function obterAbaDeParceiros_(planilha) {
  const direta = planilha.getSheetByName(CONFIG.ABA_PARCEIROS);
  if (direta) return direta;
  const abas = planilha.getSheets();
  if (abas.length === 1) {
    console.log('A aba "' + CONFIG.ABA_PARCEIROS + '" não existe; usando a única aba ' +
      'disponível: "' + abas[0].getName() + '".');
    return abas[0];
  }
  if (abas.length === 0) return null;
  throw new Error('Não encontrei a aba "' + CONFIG.ABA_PARCEIROS + '". Abas disponíveis: ' +
    abas.map(function (a) { return a.getName(); }).join(', ') + '. Ajuste CONFIG.ABA_PARCEIROS.');
}

function normalizar_(texto) {
  return String(texto === null || texto === undefined ? '' : texto)
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
}

function mapearColunas_(aba) {
  const ultimaColuna = Math.max(aba.getLastColumn(), 1);
  const linha = aba.getRange(1, 1, 1, ultimaColuna).getValues()[0];
  const porCabecalho = {};
  const semEspaco = {};
  linha.forEach(function (valor, indice) {
    const chave = normalizar_(valor);
    if (!chave) return;
    porCabecalho[chave] = indice + 1;
    // Segunda chave sem espaços: "Endereço de e-mail" casa com "endereco de email".
    semEspaco[chave.replace(/ /g, '')] = indice + 1;
  });
  const mapa = {};
  Object.keys(ALIAS_COLUNAS).forEach(function (campo) {
    const aliases = ALIAS_COLUNAS[campo];
    for (let i = 0; i < aliases.length; i++) {
      const direto = porCabecalho[aliases[i]];
      const semEspacoAlias = semEspaco[aliases[i].replace(/ /g, '')];
      if (direto || semEspacoAlias) {
        mapa[campo] = direto || semEspacoAlias;
        return;
      }
    }
  });
  return mapa;
}

function lerParceiros_() {
  const planilha = obterPlanilha_();
  const aba = obterAbaDeParceiros_(planilha);
  if (!aba) {
    throw new Error('A planilha não tem nenhuma aba.');
  }
  const mapa = mapearColunas_(aba);
  if (!temColunasDeContato_(mapa)) {
    throw new Error(erroDeCabecalho_(aba.getName()));
  }
  const ultimaLinha = aba.getLastRow();
  if (ultimaLinha < 2) return [];

  const valores = aba.getRange(2, 1, ultimaLinha - 1, Math.max(aba.getLastColumn(), 1)).getValues();
  const parceiros = [];
  valores.forEach(function (linha, indice) {
    const numero = indice + 2;
    const nome = nomeDaLinha_(linha, mapa);
    const email = texto_(linha[mapa.email - 1]);
    if (!nome && !email) return;
    parceiros.push({
      linha: numero,
      nome: nome,
      email: email,
      instituicao: mapa.instituicao ? texto_(linha[mapa.instituicao - 1]) : '',
      status: mapa.status ? normalizar_(linha[mapa.status - 1]) : '',
    });
  });
  return parceiros;
}

/** Precisa de e-mail e de pelo menos uma coluna de nome. */
function temColunasDeContato_(mapa) {
  return !!(mapa.email && (mapa.nome || mapa.nomeProprio || mapa.nomeArquivo));
}

function erroDeCabecalho_(nomeAba) {
  return 'Não reconheci as colunas de nome e e-mail na linha 1 da aba "' + nomeAba + '". ' +
    'Cabeçalhos aceitos: ' + ALIAS_COLUNAS.nome.join(', ') + ' (ou First Name + Last Name) ' +
    '/ ' + ALIAS_COLUNAS.email.join(', ') + '.';
}

/**
 * Monta o nome da linha. Na exportação do Google Contacts o nome vem dividido
 * em "First Name" e "Last Name"; numa planilha comum vem numa coluna "Nome" só.
 */
function nomeDaLinha_(linha, mapa) {
  const partes = [];
  if (mapa.nomeProprio) partes.push(texto_(linha[mapa.nomeProprio - 1]));
  if (mapa.sobrenome) partes.push(texto_(linha[mapa.sobrenome - 1]));
  const composto = partes.filter(function (p) { return p.length > 0; }).join(' ');
  if (composto) return composto;
  if (mapa.nome) return texto_(linha[mapa.nome - 1]);
  if (mapa.nomeArquivo) return texto_(linha[mapa.nomeArquivo - 1]);
  return '';
}

function registrarEnvio_(aba, mapa, linha, status, observacao) {
  if (mapa.status) aba.getRange(linha, mapa.status).setValue(status);
  if (mapa.data) aba.getRange(linha, mapa.data).setValue(new Date());
  if (mapa.erro) aba.getRange(linha, mapa.erro).setValue(observacao || '');
}

function registrarHistorico_(planilha, registros) {
  if (!registros || !registros.length) return;
  const aba = obterAba_(planilha, CONFIG.ABA_HISTORICO, true);
  if (!aba) return;
  if (aba.getLastRow() === 0) {
    aba.appendRow(['Data e hora', 'Parceiro', 'E-mail', 'Instituição', 'Resultado', 'Detalhe']);
  }
  registros.forEach(function (registro) {
    aba.appendRow(registro);
  });
}

function escaparHtml_(texto) {
  return String(texto)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function emailValido_(email) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(String(email || '').trim());
}

function texto_(valor) {
  return String(valor === null || valor === undefined ? '' : valor).trim();
}

function contaAtual_() {
  try {
    return Session.getActiveUser().getEmail();
  } catch (erro) {
    return '';
  }
}

function fusoDoScript_() {
  try {
    return Session.getScriptTimeZone();
  } catch (erro) {
    return '';
  }
}

function cotasRestantes_() {
  try {
    return MailApp.getRemainingDailyQuota();
  } catch (erro) {
    return null;
  }
}

function removerGatilhosDaFuncao_(nomeFuncao) {
  let removidos = 0;
  ScriptApp.getProjectTriggers().forEach(function (gatilho) {
    if (gatilho.getHandlerFunction() === nomeFuncao) {
      ScriptApp.deleteTrigger(gatilho);
      removidos++;
    }
  });
  return removidos;
}

function resumoTexto_(resumo) {
  const linhas = [
    resumo.simulacao ? 'SIMULAÇÃO (nada foi enviado)' : 'ENVIO CONCLUÍDO',
    'Linhas na planilha: ' + resumo.totalDeLinhas,
    resumo.simulacao ? 'Seriam enviados: ' + resumo.simulados : 'Enviados: ' + resumo.enviados,
    'Já estavam enviados (ignorados): ' + resumo.jaEnviados,
    'E-mails repetidos (ignorados): ' + resumo.duplicados,
    'E-mail inválido: ' + resumo.emailInvalido,
    'Erros: ' + resumo.erros,
    'Início: ' + resumo.inicio + ' · Fim: ' + resumo.fim,
  ];
  return linhas.join('\n');
}

function enviarResumo_(resumo) {
  if (!emailValido_(CONFIG.EMAIL_RESUMO)) return;
  GmailApp.sendEmail(CONFIG.EMAIL_RESUMO, 'Resumo do envio de Natal — DIOAC', resumoTexto_(resumo), {
    name: CONFIG.NOME_REMETENTE,
  });
}
