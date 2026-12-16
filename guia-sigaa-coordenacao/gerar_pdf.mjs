/**
 * Gera Guia_SIGAA_Coordenacao.pdf a partir do HTML, com Chromium headless.
 *
 * Uso: instale as dependências em uma pasta de projeto que contenha
 * package.json e node_modules, depois aponte CHROME_MODULES para essa pasta:
 *   npm install puppeteer-core @sparticuz/chromium
 *   CHROME_MODULES=/caminho/da/pasta-do-projeto node gerar_pdf.mjs
 *
 * O HTML continua sendo a fonte de verdade: este script apenas injeta
 * @font-face locais (substitutos métricos de Arial / Lucida Handwriting em
 * Linux) e imprime com preferCSSPageSize (A4 vertical definido no CSS).
 */
import { readFileSync, writeFileSync, copyFileSync, mkdirSync, existsSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, resolve, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';

const AQUI = dirname(fileURLToPath(import.meta.url));
const MODULOS = resolve(process.env.CHROME_MODULES || AQUI);
const req = createRequire(join(MODULOS, 'package.json'));
const puppeteer = req('puppeteer-core');
const chromium = req('@sparticuz/chromium').default;
const { inflate, setupLambdaEnvironment } = req('@sparticuz/chromium');

const HTML = join(AQUI, 'Guia_SIGAA_Coordenacao.html');
const PDF = join(AQUI, 'Guia_SIGAA_Coordenacao.pdf');
const TEMP_HTML = join(tmpdir(), 'Guia_SIGAA_Coordenacao__pdf.html');
const FONTS_DIR = join(tmpdir(), 'fonts');
const PREVIEW_DIR = join(tmpdir(), 'guia-preview');

// 1) Fontes métricas (Arial -> Liberation Sans; cursiva -> itálico)
mkdirSync(FONTS_DIR, { recursive: true });
const FONTES = {
  'LiberationSans-Regular.ttf': join(AQUI, 'assets/fontes/LiberationSans-Regular.ttf'),
  'LiberationSans-Bold.ttf': join(AQUI, 'assets/fontes/LiberationSans-Bold.ttf'),
  'LiberationSans-Italic.ttf': join(AQUI, 'assets/fontes/LiberationSans-Italic.ttf'),
  'LiberationSans-BoldItalic.ttf': join(AQUI, 'assets/fontes/LiberationSans-BoldItalic.ttf'),
};
for (const [nome, origem] of Object.entries(FONTES)) {
  const destino = join(FONTS_DIR, nome);
  if (!existsSync(destino)) copyFileSync(origem, destino);
}
const ff = (family, weight, style, file) => `
@font-face{font-family:'${family}';font-weight:${weight};font-style:${style};
  src:url('file://${join(FONTS_DIR, file)}') format('truetype');}`;
const FONT_CSS = [
  ff('Arial', 400, 'normal', 'LiberationSans-Regular.ttf'),
  ff('Arial', 700, 'normal', 'LiberationSans-Bold.ttf'),
  ff('Arial', 400, 'italic', 'LiberationSans-Italic.ttf'),
  ff('Arial', 700, 'italic', 'LiberationSans-BoldItalic.ttf'),
  ff('Lucida Handwriting', 400, 'normal', 'LiberationSans-Italic.ttf'),
].join('\n');

// 2) HTML temporário com <base> para os assets e fontes locais
let html = readFileSync(HTML, 'utf8');
html = html.replace('<head>', `<head>\n<base href="file://${AQUI}/">\n<style>${FONT_CSS}</style>`);
writeFileSync(TEMP_HTML, html, 'utf8');

// 3) Bibliotecas compartilhadas do Chromium (ambiente não-Lambda)
const libdir = await inflate(join(MODULOS, 'node_modules/@sparticuz/chromium/bin/al2023.tar.br'));
setupLambdaEnvironment(join(libdir, 'lib'));

const exe = await chromium.executablePath();
const browser = await puppeteer.launch({
  executablePath: exe,
  args: [...chromium.args, '--allow-file-access-from-files', '--font-render-hinting=none'],
  headless: 'shell',
});
const page = await browser.newPage();
await page.setViewport({ width: 794, height: 1123, deviceScaleFactor: 1 });
await page.goto(`file://${TEMP_HTML}`, { waitUntil: 'networkidle0' });
await page.evaluate(() => document.fonts.ready);

// 3a) Recusa exportar se algum bloco fixo ou texto exceder seu retângulo.
const overflow = await page.evaluate(() => {
  const seletor = [
    '.caixa .interno', '.passo .txt', '.card-fluxo .abs', '.card-sumario .abs',
    '.titulo-func', '.caminho .tr', '.equipe-linha', '.apresentacao .abs',
    '.etapa-fluxo .abs', '.card-sumario ul', '.reserva'
  ].join(',');
  return [...document.querySelectorAll(seletor)]
    .filter(el => el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2)
    .map(el => ({
      pagina: el.closest('.pagina')?.dataset.pagina,
      classe: String(el.className),
      texto: (el.innerText || '').replace(/\s+/g, ' ').slice(0, 90),
      altura: `${el.scrollHeight}/${el.clientHeight}`,
      largura: `${el.scrollWidth}/${el.clientWidth}`,
    }));
});
if (overflow.length) {
  console.error('Overflow detectado; PDF não exportado:', JSON.stringify(overflow, null, 2));
  await browser.close();
  process.exit(1);
}

await page.pdf({
  path: PDF,
  printBackground: true,
  preferCSSPageSize: true,
  displayHeaderFooter: false,
  margin: { top: 0, right: 0, bottom: 0, left: 0 },
});

// 4) Prévias PNG por página (inspeção visual; ficam em /tmp)
mkdirSync(PREVIEW_DIR, { recursive: true });
const paginas = await page.$$('.pagina');
for (let i = 0; i < paginas.length; i++) {
  await paginas[i].screenshot({ path: join(PREVIEW_DIR, `pag-${String(i + 1).padStart(2, '0')}.png`) });
}
console.log(`PDF gerado: ${PDF} (${paginas.length} páginas)`);
console.log(`Prévias: ${PREVIEW_DIR}`);
await browser.close();
