# -*- coding: utf-8 -*-
"""Verificação executável das travas editoriais do Guia SIGAA — Coordenação.

Uso: python3 verificar.py
Checa o HTML (geometria, paleta, templates, numeração) e, se o pypdf
estiver disponível, o PDF gerado (13 páginas A4 verticais e textos-chave).
"""
import re
import sys
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
HTML = (ROOT / "Guia_SIGAA_Coordenacao.html").read_text(encoding="utf-8")
PDF = ROOT / "Guia_SIGAA_Coordenacao.pdf"

erros = []
ok = []


def checa(cond, msg):
    (ok if cond else erros).append(msg)


# --- Formato da página ----------------------------------------------------
checa("@page{ size:A4 portrait; margin:0; }" in HTML, "@page A4 vertical, margem 0")
checa("width:21.00cm;height:29.70cm" in HTML, "página 21,00 cm × 29,70 cm")

# --- Logos oficiais: originais RGBA, proporção coincidente com as caixas ---
for nome in ("logo60-capa.png", "logo60-selo.png"):
    arquivo = ROOT / "assets" / nome
    checa(arquivo.is_file(), f"asset oficial {nome} presente")
    if arquivo.is_file():
        with arquivo.open("rb") as f:
            cabecalho = f.read(26)
        width, height = struct.unpack(">II", cabecalho[16:24])
        color_type = cabecalho[25]
        checa((width, height) == (1718, 1494),
              f"{nome}: dimensões originais 1718 × 1494 px ({width} × {height})")
        checa(color_type == 6, f"{nome}: PNG RGBA transparente (color type {color_type})")

# --- Páginas e templates -------------------------------------------------
paginas = re.findall(r'<section class="pagina[^"]*"([^>]*)>', HTML)
checa(len(paginas) == 13, f"13 páginas (encontradas: {len(paginas)})")
tpl = re.findall(r'data-template="([A-E])"', HTML)
checa(tpl == ["A", "B", "C", "E"] + ["D"] * 9,
      f"sequência de templates A, B, C, E, D×9 (encontrada: {''.join(tpl)})")

# --- Cabeçalho fixo ------------------------------------------------------
for rot, estilo in [
    ("Faixa 1", "top:0;width:21.00cm;height:0.24cm;background:#D9A441"),
    ("Faixa 2", "top:0.24cm;width:14.07cm;height:0.20cm;background:#7D1237"),
    ("Faixa 3", "top:0.42cm;width:11.80cm;height:0.20cm;background:#12A5A6"),
]:
    checa(HTML.count(estilo) == 12, f"{rot}: 12 páginas internas, medidas/cor exatas")
checa(HTML.count('class="abs rotulo-guia"') == 12, "rótulo GUIA SIGAA em 12 páginas")
checa(HTML.count('class="abs selo"') == 12, "selo UFMA 60 ANOS em 12 páginas")
checa(HTML.count('left:17.88cm;top:1.05cm;width:1.85cm;height:1.61cm') == 12,
      "selo em x=17,88 / y=1,05 / 1,85 × 1,61 cm")

# --- Rodapé fixo ----------------------------------------------------------
checa(HTML.count('class="rodape"') == 12, "barra de rodapé em 12 páginas")
checa("top:28.80cm;width:21.00cm;height:0.90cm" in HTML,
      "rodapé y=28,80 cm, 21,00 × 0,90 cm, #5E0C2A")
nums = re.findall(r'<span class="numero">(\d{2})</span>', HTML)
checa(nums == [f"{i:02d}" for i in range(2, 14)],
      f"numeração 02…13 em dois dígitos (encontrada: {nums})")

# --- Paleta ---------------------------------------------------------------
for nome, cor in [
    ("bordô escuro", "#5E0C2A"), ("vinho", "#7D1237"), ("dourado", "#D9A441"),
    ("teal", "#12A5A6"), ("verde", "#2E7D59"), ("vermelho", "#B33A4B"),
    ("cinza", "#6B6B6B"), ("papel", "#FCFBF8"), ("areia", "#F2EEE6"),
    ("creme", "#FFF9EE"), ("borda", "#E2DACD"), ("tinta", "#191919"),
]:
    checa(cor in HTML, f"cor {nome} {cor} presente")

# --- Template C -----------------------------------------------------------
for x, y in [(1.27, 5.50), (10.88, 5.50), (1.27, 11.60), (10.88, 11.60),
             (1.27, 17.70), (10.88, 17.70)]:
    checa(f"left:{x:.2f}cm;top:{y:.2f}cm;width:8.85cm;height:5.55cm" in HTML,
          f"card do sumário em x={x:.2f} / y={y:.2f} / 8,85 × 5,55 cm")
checa(HTML.count('class="tarja" style="background:') == 6,
      "6 tarjas superiores de 0,32 cm nas cores dos eixos")
checa("left:1.27cm;top:24.00cm;width:18.46cm;height:3.00cm" in HTML,
      "caixa APRESENTAÇÃO em 1,27 / 24,00 / 18,46 × 3,00 cm")

# --- Template D -----------------------------------------------------------
checa(HTML.count('data-passo="') == 36, "36 passos numerados (9 páginas × 4)")
checa(HTML.count('class="badge"') == 36, "36 badges bordô 0,88 × 0,80 cm")
checa(HTML.count('>TELA DO SIGAA</div>') == 9, "9 rótulos TELA DO SIGAA")
checa(HTML.count("Fonte: SIGAA, 2026") == 9, "9 legendas Fonte: SIGAA, 2026")
checa(HTML.count('data-reserva="tela-sigaa"') == 10,
      "10 espaços reservados (8 únicos + 2 etapas na página 13)")
checa(HTML.count("left:1.27cm;top:15.70cm;width:18.08cm;height:11.30cm") == 8,
      "8 capturas únicas em 18,08 × 11,30 cm")
checa(HTML.count("left:1.27cm;top:15.70cm;width:18.08cm;height:4.30cm") == 1 and
      HTML.count("left:1.27cm;top:20.35cm;width:18.08cm;height:4.30cm") == 1,
      "2 capturas empilhadas de 18,08 × 4,30 cm")
checa(HTML.count('class="abs caminho"') == 9, "9 caixas CAMINHO NO SIGAA")
checa(HTML.count("left:1.27cm;top:4.64cm;width:18.46cm;height:1.32cm") +
      HTML.count("left:1.27cm;top:4.64cm;width:18.46cm;height:1.85cm") == 9,
      "caixas de caminho em y=4,64 cm, altura 1,32 ou 1,85 cm")
for cor in ["#7D1237", "#12A5A6", "#D9A441", "#2E7D59", "#B33A4B", "#6B6B6B"]:
    checa(f'data-cor-eixo="{cor}"' in HTML, f"eixo com cor {cor} aplicado")
checa(HTML.count('data-layout="coluna"') == 7 and HTML.count('data-layout="grade"') == 2,
      "7 páginas em coluna única + caixa lateral; 2 páginas em grade 2 colunas")

# --- Template E -----------------------------------------------------------
checa(HTML.count('class="abs card-fluxo"') == 4,
      "4 cards sequenciais 3,94 × 2,62 cm")
checa(HTML.count('class="abs separador"') == 3, "3 separadores '>' 14 pt #D9A441")
checa("left:1.27cm;top:9.60cm;width:18.09cm;height:16.80cm" in HTML,
      "área de fluxograma em largura total 18,09 cm")

# --- PDF ------------------------------------------------------------------
if PDF.exists():
    try:
        from pypdf import PdfReader
        r = PdfReader(str(PDF))
        checa(len(r.pages) == 13, f"PDF com 13 páginas (encontradas: {len(r.pages)})")
        tamanhos = [(round(float(p.mediabox.width), 1), round(float(p.mediabox.height), 1))
                    for p in r.pages]
        checa(all(abs(w - 595.3) < 1.5 and abs(h - 841.9) < 1.5 for w, h in tamanhos),
              f"todas as páginas A4 vertical ({tamanhos[0][0]} × {tamanhos[0][1]} pt)")
        textos = [(p.extract_text() or "") for p in r.pages]
        checa("GUIA SIGAA — COORDENAÇÃO" in textos[0], "capa com título no PDF")
        checa("Orientações práticas para a gestão acadêmica" in textos[0],
              "frase da capa conforme o título do Manual do Coordenador 2026")
        checa("EQUIPE TÉCNICA" in textos[1], "expediente no PDF")
        checa("CONHEÇA OS PRINCIPAIS TÓPICOS DO GUIA" in textos[2], "sumário no PDF")
        checa(all("GUIA SIGAA" in t and "DIOAC | PROEN | UFMA" in t for t in textos[1:]),
              "cabeçalho e rodapé fixos em todas as páginas internas")
        checa(all("COMO FAZER" in t and "TELA DO SIGAA" in t and "Fonte: SIGAA, 2026" in t
                  for t in textos[4:]),
              "blocos estruturais do Template D em todas as 9 páginas")
    except ImportError:
        print("AVISO: pypdf não instalado; verificação do PDF pulada.")
else:
    print("AVISO: PDF ainda não gerado; verificação do PDF pulada.")

# --- Resultado ------------------------------------------------------------
for msg in ok:
    print("OK   ", msg)
for msg in erros:
    print("FALHA", msg)
print(f"\n{len(ok)} verificações aprovadas, {len(erros)} falhas.")
sys.exit(1 if erros else 0)
