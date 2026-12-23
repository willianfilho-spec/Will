"""Base documental e busca lexical BM25 (sem rede e sem dependências para a busca)."""
import csv
import json
import math
import re
import unicodedata
from collections import Counter
from pathlib import Path

PARADAS = set(
    "a o as os um uma de do da dos das em no na nos nas por para com sem sob e ou que se ao aos "
    "qual quais como quando onde quem e sao ser esta este essa esse isso pode posso deve "
    "ha foi mais nao sim ja seu sua seus suas me meu minha sobre entre ate art artigo "
    "possivel fazer depois antes termina terminar apos".split()
)


def normalizar(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto or "")
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def radical(p: str) -> str:
    if len(p) < 5:
        return p
    for suf in ("amentos", "imentos", "amento", "imento", "acoes", "acao", "idades", "idade",
                "mente", "ados", "adas", "idos", "idas", "ado", "ada", "ar", "er", "ir", "es", "s"):
        if p.endswith(suf) and len(p) - len(suf) >= 4:
            return p[: -len(suf)]
    return p


def termos(texto: str) -> list[str]:
    # junta "1.892" em "1892" antes de separar as palavras
    texto = re.sub(r"(?<=\d)\.(?=\d{3})", "", texto)
    return [radical(p) for p in normalizar(texto).split() if len(p) > 1 and p not in PARADAS]


def artigos_citados(texto: str) -> set[int]:
    """Números de artigos em 'art. 5º', 'Art. 1o', 'artigos 125 e 126', 'arts. 3, 4 e 5'."""
    achados = set()
    for m in re.finditer(
        r"(?i)\bart(?:s?\.|igos?)\s*(\d{1,4}(?:\s*[ºo°])?(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d{1,4}(?!\s*/)(?:\s*[ºo°])?)*)",
        texto,
    ):
        achados.update(int(n) for n in re.findall(r"\d+", m.group(1)))
    return achados


def _partir(texto: str, limite: int = 1800) -> list[str]:
    """Divide por artigo; blocos longos são divididos por parágrafo."""
    blocos = re.split(r"(?m)^(?=\s*Art\.?\s*\d)", texto)
    saida = []
    for bloco in blocos:
        atual = ""
        for par in re.split(r"\n+", bloco):
            while len(par) > limite:
                saida.append(par[:limite])
                par = par[limite:]
            if atual and len(atual) + len(par) > limite:
                saida.append(atual)
                atual = ""
            atual = (atual + "\n" + par).strip()
        if atual:
            saida.append(atual)
    return saida


def _ler_arquivo(arq: Path) -> list[tuple[int | None, str]]:
    ext = arq.suffix.lower()
    if ext == ".pdf":
        from pypdf import PdfReader
        return [(i, p.extract_text() or "") for i, p in enumerate(PdfReader(arq).pages, 1)]
    if ext == ".docx":
        from docx import Document
        d = Document(arq)
        linhas = [p.text for p in d.paragraphs]
        linhas += [" | ".join(c.text for c in r.cells) for t in d.tables for r in t.rows]
        return [(None, "\n".join(linhas))]
    bruto = arq.read_bytes()
    try:
        return [(None, bruto.decode("utf-8-sig"))]
    except UnicodeDecodeError:
        return [(None, bruto.decode("cp1252", errors="replace"))]


class Base:
    def __init__(self, pasta: Path):
        self.trechos: list[dict] = []
        self.alteracoes: list[dict] = []
        self.problemas: list[str] = []
        self._carregar_publica(pasta / "base_publica.json")
        self._carregar_pastas(pasta)
        arq = pasta / "remissoes.json"
        self.remissoes = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
        self._indexar()

    def _carregar_publica(self, arq: Path) -> None:
        if not arq.exists():
            return
        dados = json.loads(arq.read_text(encoding="utf-8"))
        self.trechos.extend(dados["trechos"])
        self.alteracoes = dados.get("alteracoes", [])

    def _catalogo(self, pasta: Path) -> dict:
        arq = pasta / "catalogo.csv"
        if not arq.exists():
            return {}
        texto = _ler_arquivo(arq)[0][1]
        return {r["arquivo"].strip().lower(): r
                for r in csv.DictReader(texto.splitlines(), delimiter=";") if r.get("arquivo")}

    def _carregar_pastas(self, pasta: Path) -> None:
        catalogo = self._catalogo(pasta)
        tipos = {"normas": "norma", "resolucoes": "norma", "manuais": "procedimento",
                 "procedimentos": "procedimento"}
        for sub, tipo in tipos.items():
            for arq in sorted((pasta / sub).rglob("*")):
                if arq.suffix.lower() not in {".pdf", ".docx", ".md", ".txt"}:
                    continue
                ficha = catalogo.get(arq.name.lower(), {})
                situacao = (ficha.get("situacao") or "").strip() or "Vigência não verificada."
                if normalizar(situacao).startswith("revogad"):
                    continue
                try:
                    paginas = _ler_arquivo(arq)
                except Exception as e:  # um arquivo ruim não pode derrubar o sistema
                    self.problemas.append(f"{arq.name}: não foi possível ler ({type(e).__name__})")
                    continue
                antes = len(self.trechos)
                for pagina, texto in paginas:
                    for parte in _partir(texto):
                        self.trechos.append({
                            "titulo": (ficha.get("titulo") or "").strip() or arq.stem,
                            "tipo": tipo, "vigencia": situacao, "norma": None,
                            "secao": f"página {pagina}" if pagina else "",
                            "arts": sorted({int(n) for n in re.findall(r"(?m)^\s*Art\.?\s*(\d+)", parte)}),
                            "texto": parte,
                        })
                if len(self.trechos) == antes:
                    self.problemas.append(f"{arq.name}: sem texto extraível (PDF digitalizado exige OCR)")

    def _indexar(self) -> None:
        self.freq = [Counter(termos(f"{t['titulo']} {t['secao']} {t['texto']}")) for t in self.trechos]
        self.tam = [sum(f.values()) for f in self.freq]
        self.medio = (sum(self.tam) / len(self.tam)) if self.tam else 1
        self.df = Counter(termo for f in self.freq for termo in f)

    def _obrigatorios(self, consulta: set[str]) -> dict[int, str]:
        """Trechos que acompanham um tema, para a exceção não ficar de fora."""
        achados = {}
        for r in self.remissoes:
            if radical(r["tema"]) not in consulta:
                continue
            for ref in r["trechos"]:
                for i, t in enumerate(self.trechos):
                    if t["titulo"] == ref["titulo"] and (
                        ref.get("art") in t["arts"]
                        or ("contem" in ref and normalizar(ref["contem"]) in normalizar(t["texto"]))
                    ):
                        achados.setdefault(i, ref.get("nota", ""))
                        break
        return achados

    def buscar(self, pergunta: str, max_chars: int = 9000, max_trechos: int = 6) -> list[dict]:
        consulta = set(termos(pergunta))
        arts = artigos_citados(pergunta)
        cita_1892 = bool(re.search(r"1\.?892", pergunta))
        n = len(self.trechos)
        pontos = []
        for i, f in enumerate(self.freq):
            t = self.trechos[i]
            s = 0.0
            for termo in consulta:
                tf = f.get(termo, 0)
                if tf:
                    idf = math.log(1 + (n - self.df[termo] + 0.5) / (self.df[termo] + 0.5))
                    s += idf * tf * 2.2 / (tf + 1.2 * (0.25 + 0.75 * self.tam[i] / self.medio))
            s *= {"norma": 1.2, "procedimento": 1.0}.get(t["tipo"], 0.75)
            if "Glossário" in t["secao"]:
                s *= 0.6
            if "minuta" in normalizar(t["titulo"]) and "2027" not in pergunta:
                s *= 0.3
            # artigo pedido expressamente: vai para o topo
            if arts & set(t["arts"]) and (s > 0 or cita_1892):
                s += 25 if t.get("norma") == "res1892" or not cita_1892 else 5
            if s >= 2.0:
                pontos.append((s, i))
        escolhidos, usados, por_titulo = [], 0, Counter()
        obrigatorios = self._obrigatorios(consulta)
        ordem = list(obrigatorios) + [i for _, i in sorted(pontos, reverse=True) if i not in obrigatorios]
        for i in ordem:
            titulo = self.trechos[i]["titulo"]
            if por_titulo[titulo] >= 4:  # deixa espaço para outras fontes
                continue
            t = dict(self.trechos[i])
            if obrigatorios.get(i):
                t["remissao"] = obrigatorios[i]
            # redação alterada acompanha o trecho original
            for a in self.alteracoes:
                if t.get("norma") == a["norma"] and a["artigo"] in t["arts"]:
                    t["alteracao"] = a["nota"]
            custo = len(t["texto"]) + len(t.get("alteracao", ""))
            sobra = max_chars - usados
            if custo > sobra:
                if escolhidos:
                    continue
                t["texto"] = t["texto"][: max(500, sobra - len(t.get("alteracao", "")))] + " [trecho cortado]"
            escolhidos.append(t)
            por_titulo[titulo] += 1
            usados += custo
            if len(escolhidos) >= max_trechos or usados >= max_chars:
                break
        return escolhidos
