/**
 * Gera a prévia do cartão (previa-do-cartao.html) a partir do próprio Codigo.gs.
 *
 * Assim a prévia não é uma cópia desatualizada: ela é o resultado real do código
 * que vai rodar no Apps Script. Rode de novo depois de mudar textos ou cores.
 *
 *   node testes/gerar-previa.js
 */

'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const PASTA = path.join(__dirname, '..');
const CODIGO = path.join(PASTA, 'Codigo.gs');
const SAIDA = path.join(PASTA, 'previa-do-cartao.html');

const contexto = vm.createContext({
  console,
  Date,
  Math,
  JSON,
  String,
  Number,
  Object,
  Array,
  RegExp,
});

vm.runInContext(fs.readFileSync(CODIGO, 'utf8'), contexto, { filename: 'Codigo.gs' });

function cartaoPara(tema) {
  return vm.runInContext(
    'CONFIG.CARTAO_TEMA = ' + JSON.stringify(tema) + ';' +
      'cartaoHtml_(partesDaMensagem_(' +
      '{ nome: "Kátia Simone Teixeira da Silva de La Salles",' +
      '  instituicao: "Secretaria de Estado da Educação" }))',
    contexto
  );
}

const temaAtivo = vm.runInContext('CONFIG.CARTAO_TEMA', contexto);
const temaPadrao = vm.runInContext('TEMAS_CARTAO.vinho ? "vinho" : "vinho"', contexto);
void temaPadrao;

const temas = ['vinho', 'creme', 'noite'];
const nomes = { vinho: 'Vinho & Dourado', creme: 'Creme Institucional', noite: 'Noite Natalina' };

const blocos = temas.map(function (tema) {
  const rotulo = nomes[tema] + (tema === temaAtivo ? '  ·  tema em uso' : '');
  return '<section class="bloco">' +
    '<h2>' + rotulo + '</h2>' +
    '<div class="cartao">' + cartaoPara(tema) + '</div>' +
    '</section>';
}).join('\n');

const pagina = '<!DOCTYPE html>\n' +
'<html lang="pt-BR">\n' +
'<head>\n' +
'<meta charset="UTF-8">\n' +
'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n' +
'<title>Prévia do cartão de Natal — DIOAC</title>\n' +
'<style>\n' +
'  body{margin:0;padding:32px 16px;background:#f4f1ea;font-family:Arial,Helvetica,sans-serif;color:#2c171f}\n' +
'  .topo{max-width:640px;margin:0 auto 28px auto}\n' +
'  .topo h1{margin:0 0 6px 0;font-size:20px;color:#5A021F}\n' +
'  .topo p{margin:0;font-size:13px;line-height:1.6;color:#5b3340}\n' +
'  .bloco{max-width:640px;margin:0 auto 34px auto}\n' +
'  .bloco h2{margin:0 0 10px 0;font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#8D0333}\n' +
'  .cartao{background:#fff;padding:18px;border-radius:14px;box-shadow:0 10px 30px -18px rgba(90,2,31,.45)}\n' +
'</style>\n' +
'</head>\n' +
'<body>\n' +
'<div class="topo">\n' +
'  <h1>Prévia do cartão de Natal — DIOAC</h1>\n' +
'  <p>Gerada pelo próprio <code>Codigo.gs</code>, com o nome e a instituição de exemplo. ' +
'  É assim que o cartão chega no corpo do e-mail. Para mudar, edite o <code>CONFIG</code> ' +
'  e rode <code>node testes/gerar-previa.js</code> de novo.</p>\n' +
'</div>\n' +
blocos + '\n' +
'</body>\n' +
'</html>\n';

fs.writeFileSync(SAIDA, pagina, 'utf8');

const kb = (Buffer.byteLength(pagina, 'utf8') / 1024).toFixed(1);
console.log('Prévia gerada: ' + path.relative(PASTA, SAIDA) + ' (' + kb + ' KB)');
console.log('Tema em uso: ' + temaAtivo);
