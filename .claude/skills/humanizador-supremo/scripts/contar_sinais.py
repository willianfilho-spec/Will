#!/usr/bin/env python3
"""Checagem mecânica de sinais de escrita de IA em texto em português.

Uso:
    python3 contar_sinais.py ARQUIVO [ARQUIVO...]      # relatório legível
    python3 contar_sinais.py --json ARQUIVO             # saída JSON
    python3 contar_sinais.py -                          # lê da entrada padrão
    python3 contar_sinais.py antes.txt depois.txt       # compara lado a lado

Mede três coisas, só lendo o arquivo (nunca altera nada):
  1. sinais de superfície (contrastes "não é X, é Y", anúncios, léxico, travessões...);
  2. ritmo: tamanho médio das frases e dos parágrafos e o quanto variam;
  3. caracteres invisíveis ou de formatação (espaço de largura zero, BOM etc.).

Não é detector de IA. Texto humano pode ter qualquer um destes sinais de propósito,
e texto gerado pode passar limpo. Use para comparar antes e depois de uma revisão.

Lista de sinais adaptada de scripts/contar-sinais.py do repositório
afonsolelis/humanizer (licença MIT), com acréscimos do Zero-Lero (MIT).
"""

from __future__ import annotations

import json
import re
import statistics
import sys
import unicodedata
from pathlib import Path

# (nome, regex, peso) — peso 2 = discriminador forte; 1 = só pesa por acúmulo.
SINAIS: list[tuple[str, str, int]] = [
    ("contraste-nao-X-e-Y", r"\bn[ãa]o (é |se trata |significa )?(apenas|s[óo]|somente|meramente|sobre|de)\b[^.\n]{0,90}?[,.;]\s*(mas|é|trata-se|significa)\b", 2),
    ("contraste-deixou-de-ser", r"\bdeixou de ser\b[^.\n]{0,80}\b(e )?(se tornou|passou a ser|virou)\b", 2),
    ("contraste-mais-do-que", r"\b(é|são) mais do que (um|uma|apenas|só)\b", 2),
    ("aforismo-fecho", r"\b(é o que (distingue|diferencia|separa|sustenta|garante|importa)|é a verdadeira|pense nisso|simples assim|faz toda a diferen[çc]a|um verdadeiro|uma verdadeira)\b", 2),
    ("nao-e-a-toa", r"\bn[ãa]o é (à|a) toa\b", 2),
    ("anuncio-importancia", r"\b(vale (a pena )?(ressaltar|destacar|lembrar|mencionar|notar|salientar)|é (importante|válido|fundamental) (ressaltar|destacar|notar|mencionar|lembrar)|cabe (destacar|ressaltar|salientar|mencionar)|cumpre (observar|esclarecer|destacar)|vamos (mergulhar|explorar|destrinchar))\b", 2),
    ("moldura-abertura", r"\b(no mundo (atual|de hoje|moderno)|nos dias (de hoje|atuais)|em um mundo cada vez mais|na era (digital|da informação)|no cenário atual|no contexto atual)\b", 2),
    ("conclusao-rotulada", r"(^|\n)\s*(em (suma|resumo|síntese)|resumindo|diante do exposto|por fim, conclui-se)\b", 2),
    ("chatbot", r"\b(espero que (isso )?(ajude|tenha ajudado)|[óo]tima pergunta|com certeza!|claro!|fique [àa] vontade|me avise se|estou [àa] disposi[çc][ãa]o|qualquer d[úu]vida)\b", 2),
    ("gerundio-arremate", r",\s+(destacando|ressaltando|enfatizando|evidenciando|demonstrando|refletindo|simbolizando|refor[çc]ando|garantindo|contribuindo|promovendo|consolidando|proporcionando|assegurando|elevando|otimizando|facilitando|permitindo)\b", 1),
    ("gerundismo", r"\b(estaremos|estarei|vamos estar|vou estar|estará|estarão)\s+\w+ndo\b", 2),
    ("lexico-ia", r"\b(robust|crucial|alavanc|potencializ|impulsion|aprimor|fomenta|viabiliz|abrangent|hol[íi]stic|sinergi|paradigm|disruptiv|multifacetad|imprescind[íi]ve|primordial|tapeçaria|ecossistema|jornada|divisor de águas|em constante evolução)\w*", 1),
    ("conectivo-encadeamento", r"\b(al[ée]m disso|nesse sentido|nessa perspectiva|dessa forma|desse modo|ademais|outrossim|diante disso|por conseguinte)\b", 1),
    ("copula-inflada", r"\b(serve como|atua como|desempenha um papel|conta com|configura-se como|se destaca (por|como))\b", 1),
    ("autoridade-vaga", r"\b(estudos (mostram|apontam|indicam)|especialistas (afirmam|apontam|acreditam)|pesquisas (mostram|indicam)|a literatura aponta|é consenso que)\b", 1),
    ("se-enchimento", r"\b(faz-se necess[áa]ri|torna-se (imprescind[íi]vel|necess[áa]ri|fundamental|essencial)|é poss[íi]vel (observar|notar|verificar|perceber)|pode-se (observar|notar|perceber))\w*", 1),
    ("calque", r"\b(endere[çc]ar|performa[rn]|entregar valor|agregar valor|ao final do dia|no final do dia|startar|deletar|customizar|printar)\w*", 1),
    ("cada-vez-mais", r"\bcada vez mais\b", 1),
    ("de-forma-adj", r"\bde (forma|maneira) (eficiente|eficaz|significativa|estrat[ée]gica|consistente|robusta|abrangente|din[âa]mica|integrada|clara|simples|pr[áa]tica)\b", 1),
    ("travessao", r"—", 1),
    ("meia-risca", r"(?<=\w)\s?–\s?(?=\w)", 1),
    ("hifen-como-travessao", r"(?<=\w) -{1,2} (?=\w)", 1),
    ("negrito-rotulo", r"^\s*[-*]\s+\*\*[^*\n]+:\*\*", 1),
    ("emoji-seta", r"[\U0001F300-\U0001FAFF✅✨→]", 1),
    ("aspas-curvas", r"[“”]", 1),
]

# Caracteres invisíveis ou de formatação que costumam vir de cópia/geração.
INVISIVEIS = {
    "​": "ZERO WIDTH SPACE",
    "‌": "ZERO WIDTH NON-JOINER",
    "‍": "ZERO WIDTH JOINER",
    "⁠": "WORD JOINER",
    "﻿": "BOM / ZERO WIDTH NO-BREAK SPACE",
    "­": "SOFT HYPHEN",
    " ": "NO-BREAK SPACE",
    " ": "NARROW NO-BREAK SPACE",
    "‎": "LEFT-TO-RIGHT MARK",
    "‏": "RIGHT-TO-LEFT MARK",
}

_FIM_FRASE = re.compile(r"(?<=[.!?…])\s+(?=[\"'“(«]?[A-ZÁÉÍÓÚÂÊÔÃÕÀÇ0-9])")
_BLOCO_CODIGO = re.compile(r"```.*?```", re.S)


def _prosa(texto: str) -> str:
    """Remove blocos de código, que não devem ser medidos como prosa."""
    return _BLOCO_CODIGO.sub(" ", texto)


def paragrafos(texto: str) -> list[str]:
    blocos = [b.strip() for b in re.split(r"\n\s*\n", _prosa(texto))]
    # ignora títulos, itens de lista e linhas de tabela
    return [b for b in blocos if b and not re.match(r"^(#|[-*+] |\d+\. |\|)", b)]


def frases(texto: str) -> list[str]:
    saida: list[str] = []
    for p in paragrafos(texto):
        saida.extend(f.strip() for f in _FIM_FRASE.split(p.replace("\n", " ")) if f.strip())
    return saida


def _palavras(s: str) -> int:
    return len(re.findall(r"\w+", s))


def _estat(valores: list[int]) -> dict:
    if not valores:
        return {"n": 0, "media": 0.0, "desvio": 0.0, "cv": 0.0}
    media = statistics.fmean(valores)
    desvio = statistics.pstdev(valores) if len(valores) > 1 else 0.0
    return {
        "n": len(valores),
        "media": round(media, 1),
        "desvio": round(desvio, 1),
        "cv": round(desvio / media, 2) if media else 0.0,
    }


def analisar(texto: str) -> dict:
    prosa = _prosa(texto)
    total_palavras = _palavras(prosa)
    sinais = {}
    pontos = 0
    for nome, padrao, peso in SINAIS:
        n = len(re.findall(padrao, prosa, re.IGNORECASE | re.MULTILINE))
        if n:
            sinais[nome] = n
            pontos += n * peso
    invisiveis = {}
    for ch in texto:
        if ch in INVISIVEIS:
            invisiveis[INVISIVEIS[ch]] = invisiveis.get(INVISIVEIS[ch], 0) + 1
        elif unicodedata.category(ch) == "Cf" and ch not in "\n\t":
            nome = unicodedata.name(ch, f"U+{ord(ch):04X}")
            invisiveis[nome] = invisiveis.get(nome, 0) + 1
    rf = _estat([_palavras(f) for f in frases(texto)])
    rp = _estat([_palavras(p) for p in paragrafos(texto)])
    avisos = []
    if rf["n"] >= 6 and rf["cv"] < 0.35:
        avisos.append(f"frases de tamanho uniforme (CV {rf['cv']}; prosa humana costuma passar de 0,45)")
    if rp["n"] >= 4 and rp["media"] < 30 and rp["cv"] < 0.35:
        avisos.append(f"parágrafos curtos e uniformes (média {rp['media']} palavras)")
    if total_palavras:
        densidade = round(pontos * 1000 / total_palavras, 1)
    else:
        densidade = 0.0
    return {
        "palavras": total_palavras,
        "sinais": sinais,
        "pontos_por_mil_palavras": densidade,
        "ritmo_frases": rf,
        "ritmo_paragrafos": rp,
        "invisiveis": invisiveis,
        "avisos": avisos,
    }


def _relatorio(nome: str, r: dict) -> str:
    linhas = [f"== {nome}  ({r['palavras']} palavras)"]
    if r["sinais"]:
        linhas.append("  sinais: " + ", ".join(f"{k}={v}" for k, v in r["sinais"].items()))
    else:
        linhas.append("  sinais: nenhum")
    linhas.append(f"  densidade ponderada: {r['pontos_por_mil_palavras']} por mil palavras")
    f, p = r["ritmo_frases"], r["ritmo_paragrafos"]
    linhas.append(f"  frases: n={f['n']} média={f['media']} desvio={f['desvio']} CV={f['cv']}")
    linhas.append(f"  parágrafos: n={p['n']} média={p['media']} desvio={p['desvio']} CV={p['cv']}")
    if r["invisiveis"]:
        linhas.append("  invisíveis: " + ", ".join(f"{k}={v}" for k, v in r["invisiveis"].items()))
    for a in r["avisos"]:
        linhas.append(f"  atenção: {a}")
    return "\n".join(linhas)


def main(argv: list[str]) -> int:
    como_json = "--json" in argv
    caminhos = [a for a in argv[1:] if a != "--json"]
    if not caminhos:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    resultados = {}
    codigo = 0
    for c in caminhos:
        try:
            texto = sys.stdin.read() if c == "-" else Path(c).read_text(encoding="utf-8")
        except OSError as erro:
            print(f"ERRO {c}: {erro}", file=sys.stderr)
            codigo = 1
            continue
        resultados[c] = analisar(texto)
    if como_json:
        print(json.dumps(resultados, ensure_ascii=False, indent=2))
    else:
        print("\n".join(_relatorio(n, r) for n, r in resultados.items()))
        if len(resultados) == 2:
            (a, ra), (b, rb) = resultados.items()
            print(f"\nDensidade: {ra['pontos_por_mil_palavras']} -> {rb['pontos_por_mil_palavras']}; "
                  f"CV das frases: {ra['ritmo_frases']['cv']} -> {rb['ritmo_frases']['cv']}")
    return codigo


if __name__ == "__main__":
    sys.exit(main(sys.argv))
