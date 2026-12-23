"""Gera knowledge_base/base_publica.json a partir da base do Assistente DIOAC (../assistente-dioac).

Execute de novo quando aquela base mudar: python ferramentas/importar_base_publica.py
"""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM = RAIZ.parent / "assistente-dioac" / "index.html"
DESTINO = RAIZ / "knowledge_base" / "base_publica.json"
# A Res. 1.892 está duas vezes; fica a versão organizada por artigo, sem as quebras de palavra do PDF.
POR_ARTIGO, PDF_1892 = "resolucao-1892-por-artigo.md", "Resolução 1892.pdf"


def ler_json(html: str, marca: str):
    return json.JSONDecoder().raw_decode(html, html.index(marca) + len(marca))[0]


def main() -> None:
    html = ORIGEM.read_text(encoding="utf-8")
    registros = ler_json(html, "window.DIOAC_KNOWLEDGE=")
    info = ler_json(html, "window.DIOAC_BASE_INFO=")
    trechos: list[dict] = []
    for r in registros:
        fonte = r["source"]
        if fonte == PDF_1892:
            continue
        meta = info["sourceMeta"].get(fonte, {})
        titulo = meta.get("titulo", fonte)
        tipo = meta.get("tipo", "apoio")
        vigencia = meta.get("vigencia") or "Vigência não verificada."
        texto = r["text"]
        secao = r.get("section") or ""
        if fonte == POR_ARTIGO:
            titulo, tipo = "Res. 1.892/2019-CONSEPE", "norma"
            vigencia = ("Vigente, com alteração conhecida pela Res. 4.347/2026 (art. 131, § 4º). Outras "
                        "alterações não verificadas. Texto reorganizado por artigo: confira no ato oficial.")
            secao = secao.replace("Resolução 1892-CONSEPE — ", "")
            texto = re.sub(r"^Resolução 1892-CONSEPE[^\n]*\n(Fonte:[^\n]*\n)?\s*", "", texto)
        secao = secao.removeprefix(f"{titulo} — ")  # o título já aparece na citação
        atual = {"titulo": titulo, "tipo": tipo, "vigencia": vigencia, "norma": r.get("norma"),
                 "secao": secao, "arts": r.get("arts", []), "texto": texto}
        ant = trechos[-1] if trechos else None
        # junta os pedaços de um mesmo artigo da Res. 1.892
        if (fonte == POR_ARTIGO and ant and ant["titulo"] == titulo and ant["secao"] == secao
                and len(ant["texto"]) + len(texto) < 2800):
            ant["texto"] = f"{ant['texto']}\n{texto}".strip()
        elif texto.strip():
            trechos.append(atual)
    alteracoes = [{
        "norma": a["alvoNorma"], "artigo": a["artigo"],
        "nota": (f"{a['paragrafo']} do art. {a['artigo']} alterado pela {a['por']}, em vigor desde "
                 f"{'/'.join(reversed(a['vigenciaInicio'].split('-')))}. Redação atual: {a['redacaoNova']}"),
    } for a in info.get("amendments", [])]
    DESTINO.write_text(json.dumps(
        {"versao_origem": info["version"], "trechos": trechos, "alteracoes": alteracoes},
        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(trechos)} trechos gravados em {DESTINO} (base {info['version']})")


if __name__ == "__main__":
    main()
