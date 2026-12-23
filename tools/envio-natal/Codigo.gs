/**
 * Envio automático de mensagem de Natal
 * DIOAC — Diretoria de Integração, Organização e Gestão Acadêmica
 * PROEN — Pró-Reitoria de Ensino · Universidade Federal do Maranhão
 *
 * O que este script faz
 *   1. Lê a lista de parceiros em uma planilha do Google (nome, e-mail, instituição).
 *   2. Envia um e-mail individual e personalizado para cada parceiro pendente.
 *   3. Marca na própria planilha quem recebeu, para não enviar duas vezes.
 *   4. Grava um histórico dos envios em uma aba separada.
 *   5. Pode ser agendado para 24/12 às 19h (no fuso horário do script).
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

  // Usar só o primeiro nome no "Olá, ...". false = usar o nome completo.
  PRIMEIRO_NOME: true,

  // Cartão de Natal que aparece DENTRO do e-mail (imagem inline, não anexo).
  // Suba o arquivo no Google Drive da conta da DIOAC e cole o link aqui.
  // Vazio = envia só o texto, sem imagem.
  CARTAO_ID: '',

  // Largura máxima do cartão no e-mail, em pixels.
  CARTAO_LARGURA_PX: 600,

  // Texto alternativo: aparece se a imagem não carregar, e ajuda na acessibilidade.
  CARTAO_TEXTO_ALTERNATIVO: 'Cartão de Natal da DIOAC — PROEN/UFMA',

  // E-mail que recebe o teste controlado. Vazio = usa a conta logada.
  EMAIL_TESTE: '',

  // E-mail que recebe o resumo do envio. Vazio = ninguém recebe resumo.
  EMAIL_RESUMO: '',

  // Dados usados no teste controlado, para não depender da planilha.
  NOME_TESTE: 'Parceiro(a)',
  INSTITUICAO_TESTE: '',

  // Pausa entre um envio e outro, em milissegundos (evita bloqueio por excesso).
  PAUSA_ENTRE_ENVIOS_MS: 1200,

  // Limite de envios por execução. Proteção caso a lista esteja errada.
  LIMITE_POR_EXECUCAO: 400,

  // Assunto do e-mail.
  ASSUNTO: 'Feliz Natal — DIOAC · PROEN/UFMA',

  // Texto da mensagem. {nome} e {instituicao} são trocados pelos dados de cada
  // parceiro. Se a instituição estiver vazia, o texto usa "sua equipe".
  MENSAGEM: [
    'Olá, {nome},',
    '',
    'Nesta véspera de Natal, a equipe da DIOAC deseja a você e a todos da {instituicao} um Feliz Natal — de paz, com saúde e com tempo para estar junto de quem você ama.',
    '',
    'Agradecemos a parceria ao longo de 2026. Cada conversa, cada encaminhamento e cada trabalho conjunto ajudaram a gente a cuidar melhor do calendário, dos processos e dos serviços acadêmicos que chegam aos estudantes da UFMA.',
    '',
    'Que 2027 venha com boas causas e parcerias ainda melhores.',
    '',
    'Feliz Natal!',
    '',
    'Diretoria de Integração, Organização e Gestão Acadêmica (DIOAC)',
    'Pró-Reitoria de Ensino (PROEN) · Universidade Federal do Maranhão',
    '(98) 3272-8737 · dioac.proen@ufma.br',
  ].join('\n'),
};

// Nomes de cabeçalho aceitos em cada coluna da planilha.
// O script procura esses nomes na linha 1 (ignora maiúsculas e acentos).
const ALIAS_COLUNAS = {
  nome: ['nome', 'nome do parceiro', 'parceiro', 'contato', 'nome completo', 'nome do contato'],
  email: ['email', 'e mail', 'email do parceiro', 'endereco de email', 'endereco eletronico', 'correio'],
  instituicao: ['instituicao', 'orgao', 'empresa', 'unidade', 'lotacao', 'instituicao ou orgao'],
  status: ['status', 'situacao', 'status do envio', 'situacao do envio'],
  data: ['data envio', 'data do envio', 'data de envio', 'enviado em'],
  erro: ['erro', 'mensagem de erro', 'observacao', 'falha'],
};

// ==========================================================================
// 2. FUNÇÕES QUE VOCÊ CHAMA PELO MENU DO APPS SCRIPT
// ==========================================================================

/**
 * Diagnóstico: mostra a conta, o fuso horário, a planilha encontrada,
 * as colunas reconhecidas, quantos parceiros estão pendentes e a cota de envio.
 * Rode esta função primeiro.
 */
function verificarConfiguracao() {
  const info = {
    contaLogada: contaAtual_(),
    fusoDoScript: fusoDoScript_(),
    modoTeste: CONFIG.SO_TESTE,
    cotasRestantesHoje: cotasRestantes_(),
  };

  try {
    const planilha = obterPlanilha_();
    info.planilha = planilha.getName();
    info.urlPlanilha = planilha.getUrl();
    info.cartao = infoCartao_();
    if (info.cartao.erro) {
      info.avisoCartao = 'O cartão não pôde ser lido: ' + info.cartao.erro;
    } else if (info.cartao.configurado && info.cartao.imagem === false) {
      info.avisoCartao = 'O arquivo do cartão não é uma imagem (' + info.cartao.tipo + ').';
    }
    const aba = obterAba_(planilha, CONFIG.ABA_PARCEIROS, false);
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
 * Teste controlado: envia a mensagem UMA vez, para você mesmo (ou para o e-mail
 * de CONFIG.EMAIL_TESTE, se definido), com o assunto marcado como [TESTE].
 * Não altera o status da planilha.
 */
function testarEnvio() {
  const destino = (CONFIG.EMAIL_TESTE || contaAtual_() || CONFIG.CONTA_REMETENTE);
  if (!emailValido_(destino)) {
    throw new Error('Não sei para quem enviar o teste. Defina CONFIG.EMAIL_TESTE.');
  }
  const modelo = {
    nome: CONFIG.NOME_TESTE || 'Parceiro(a)',
    instituicao: CONFIG.INSTITUICAO_TESTE || '',
  };
  exigirCartao_();
  const montada = montarMensagem_(modelo);
  GmailApp.sendEmail(destino, '[TESTE] ' + montada.assunto, montada.texto,
    opcoesDeEnvio_(montada));
  console.log('Teste enviado para ' + destino + '. Confira a caixa de entrada (e o spam).');
}

/**
 * Envia a mensagem de Natal para todos os parceiros pendentes.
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
  const aba = obterAba_(planilha, CONFIG.ABA_PARCEIROS, false);
  if (!aba) {
    throw new Error('Não encontrei a aba "' + CONFIG.ABA_PARCEIROS +
      '". Confira o nome em CONFIG.ABA_PARCEIROS.');
  }
  const mapa = mapearColunas_(aba);
  if (!mapa.nome || !mapa.email) {
    throw new Error('Não reconheci as colunas de nome e e-mail na linha 1 da aba "' +
      aba.getName() + '". Cabeçalhos aceitos: ' + ALIAS_COLUNAS.nome.join(', ') +
      ' / ' + ALIAS_COLUNAS.email.join(', '));
  }

  exigirCartao_();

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
      GmailApp.sendEmail(p.email, montada.assunto, montada.texto,
        opcoesDeEnvio_(montada));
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
// 4. APOIO (não precisa mexer aqui)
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
  const aba = obterAba_(planilha, CONFIG.ABA_PARCEIROS, false);
  if (!aba) {
    throw new Error('Não encontrei a aba "' + CONFIG.ABA_PARCEIROS + '".');
  }
  const mapa = mapearColunas_(aba);
  if (!mapa.nome || !mapa.email) {
    throw new Error('Não reconheci as colunas de nome e e-mail na linha 1 da aba "' +
      aba.getName() + '".');
  }
  const ultimaLinha = aba.getLastRow();
  if (ultimaLinha < 2) return [];

  const valores = aba.getRange(2, 1, ultimaLinha - 1, Math.max(aba.getLastColumn(), 1)).getValues();
  const parceiros = [];
  valores.forEach(function (linha, indice) {
    const numero = indice + 2;
    const nome = texto_(linha[mapa.nome - 1]);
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

function montarMensagem_(parceiro) {
  const nomeCompleto = texto_(parceiro.nome);
  const nome = CONFIG.PRIMEIRO_NOME && nomeCompleto
    ? nomeCompleto.split(/\s+/)[0]
    : (nomeCompleto || 'parceiro(a)');
  const instituicao = texto_(parceiro.instituicao) || 'sua equipe';
  const corpo = CONFIG.MENSAGEM
    .replace(/\{nome\}/g, nome)
    .replace(/\{instituicao\}/g, instituicao);
  const cartao = cartaoParaHtml_();
  return {
    assunto: CONFIG.ASSUNTO,
    texto: corpo,
    html: textoParaHtml_(corpo, cartao),
    inlineImages: cartao ? { cartao: cartaoBlob_() } : {},
  };
}

/**
 * Descrição do cartão para o HTML. null quando não há cartão configurado
 * ou quando o arquivo não pôde ser lido.
 */
function cartaoParaHtml_() {
  if (!CONFIG.CARTAO_ID) return null;
  if (!cartaoBlob_()) return null;
  return {
    src: 'cid:cartao',
    largura: CONFIG.CARTAO_LARGURA_PX || 600,
    textoAlternativo: CONFIG.CARTAO_TEXTO_ALTERNATIVO || 'Cartão de Natal da DIOAC',
  };
}

/**
 * Lê o cartão do Google Drive uma única vez por execução e reaproveita o blob.
 */
let __cartaoBlob = null;
let __cartaoFalhou = false;

function cartaoBlob_() {
  if (__cartaoBlob) return __cartaoBlob;
  if (!CONFIG.CARTAO_ID || __cartaoFalhou) return null;
  try {
    __cartaoBlob = DriveApp.getFileById(CONFIG.CARTAO_ID).getBlob();
    return __cartaoBlob;
  } catch (erro) {
    __cartaoFalhou = true;
    console.log('[cartão] não consegui ler o arquivo: ' +
      (erro && erro.message ? erro.message : erro));
    return null;
  }
}

/**
 * Se um cartão foi configurado, ele precisa estar legível. Sem isso o envio
 * sai sem a imagem, que é justamente o que não se quer.
 */
function exigirCartao_() {
  if (CONFIG.CARTAO_ID && !cartaoBlob_()) {
    throw new Error('O cartão de CONFIG.CARTAO_ID não pôde ser lido. ' +
      'Confira se o arquivo está no Drive da conta ' + CONFIG.CONTA_REMETENTE +
      ' e se o link está correto. Para enviar sem imagem, deixe CARTAO_ID vazio.');
  }
}

function infoCartao_() {
  if (!CONFIG.CARTAO_ID) return { configurado: false };
  try {
    const arquivo = DriveApp.getFileById(CONFIG.CARTAO_ID);
    return {
      configurado: true,
      nome: arquivo.getName(),
      tamanhoKb: Math.round(arquivo.getSize() / 1024),
      tipo: arquivo.getMimeType(),
      imagem: arquivo.getMimeType().indexOf('image/') === 0,
    };
  } catch (erro) {
    return { configurado: true, erro: String(erro && erro.message ? erro.message : erro) };
  }
}

function blocoDoCartao_(cartao) {
  const largura = cartao.largura || 600;
  return '<div style="text-align:center;margin:18px 0 22px 0">' +
    '<img src="' + cartao.src + '" alt="' + escaparHtml_(cartao.textoAlternativo) + '" ' +
    'width="' + largura + '" style="display:block;margin:0 auto;width:100%;' +
    'max-width:' + largura + 'px;height:auto;border:0;outline:none">' +
    '</div>';
}

/**
 * Opções comuns de envio. O cartão entra como inlineImages, referenciado no
 * HTML por cid:cartao — é assim que a imagem aparece no corpo do e-mail.
 */
function opcoesDeEnvio_(montada) {
  const opcoes = {
    htmlBody: montada.html,
    name: CONFIG.NOME_REMETENTE,
    replyTo: CONFIG.CONTA_REMETENTE,
  };
  if (montada.inlineImages && Object.keys(montada.inlineImages).length) {
    opcoes.inlineImages = montada.inlineImages;
  }
  return opcoes;
}

function textoParaHtml_(texto, cartao) {
  const blocos = String(texto).split(/\n{2,}/).map(function (bloco, indice) {
    let html = '<p style="margin:0 0 14px 0">' +
      escaparHtml_(bloco).replace(/\n/g, '<br>') + '</p>';
    // O cartão entra logo depois da saudação (primeiro parágrafo).
    if (cartao && indice === 0) html += blocoDoCartao_(cartao);
    return html;
  }).join('');
  return '<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;' +
    'line-height:1.6;color:#1f2933">' + blocos + '</div>';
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
