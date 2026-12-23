"""python -m unittest discover -s tests   (usa um Ollama simulado numa porta livre)"""
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ), str(RAIZ / "ferramentas")]
import ollama_simulado  # noqa: E402

servidor = ThreadingHTTPServer(("127.0.0.1", 0), ollama_simulado.H)
threading.Thread(target=servidor.serve_forever, daemon=True).start()
tmp = tempfile.TemporaryDirectory()
os.environ.update(DIOAC_OLLAMA=f"http://127.0.0.1:{servidor.server_port}",
                  DIOAC_DADOS=f"{tmp.name}/data", DIOAC_LOGS=f"{tmp.name}/logs")

from fastapi.testclient import TestClient  # noqa: E402

from app import auth, config, main  # noqa: E402
from app.base import Base, artigos_citados  # noqa: E402

auth.salvar_usuario("teste", "senha-de-teste")
cliente = TestClient(main.app)


def entrar():
    r = cliente.post("/api/entrar", json={"usuario": "teste", "senha": "senha-de-teste"})
    return {"Authorization": "Bearer " + r.json()["token"]}


def perguntar(texto):
    r = cliente.post("/api/perguntar", json={"pergunta": texto}, headers=entrar())
    return [json.loads(x) for x in r.text.splitlines()]


class Acesso(unittest.TestCase):
    def test_exige_sessao(self):
        self.assertEqual(cliente.get("/api/estado").status_code, 401)
        self.assertEqual(cliente.post("/api/perguntar", json={"pergunta": "abc"}).status_code, 401)
        self.assertEqual(cliente.get("/docs").status_code, 404)

    def test_senha_errada_e_bloqueio(self):
        codigos = [cliente.post("/api/entrar", json={"usuario": "teste", "senha": "x"}).status_code
                   for _ in range(6)]
        self.assertEqual(codigos, [401] * 5 + [429])
        auth._falhas.clear()

    def test_recusa_ollama_remoto_e_modelo_nuvem(self):
        for campo, valor in (("OLLAMA_URL", "http://exemplo.com:11434"), ("MODELO", "x:120b-cloud")):
            antigo = getattr(config, campo)
            setattr(config, campo, valor)
            with self.assertRaises(RuntimeError):
                config.validar_local()
            setattr(config, campo, antigo)


class Busca(unittest.TestCase):
    def test_trancamento_recupera_art_125(self):
        r = main.base.buscar("Quantos períodos o estudante pode trancar o curso?")
        self.assertTrue(any(125 in t["arts"] for t in r), [t["secao"] for t in r])

    def test_artigo_pedido_vem_primeiro_com_alteracao(self):
        r = main.base.buscar("O que diz o art. 131 da Resolução 1.892 sobre a taxa de readmissão?")
        art = [t for t in r if 131 in t["arts"] and t.get("alteracao")]
        self.assertTrue(art, [t["secao"] for t in r])
        self.assertIn("CadÚnico", art[0]["alteracao"])

    def test_sem_relacao_nao_traz_fonte(self):
        self.assertEqual(main.base.buscar("xilofone quântico marciano"), [])

    def test_artigos_citados(self):
        self.assertEqual(artigos_citados("arts. 5º, 6 e 7; Art. 125, § 1º"), {5, 6, 7, 125})

    def test_documento_local_e_revogado(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "normas").mkdir()
            (p / "normas" / "nova.txt").write_bytes("Art. 1º Regra fictícia sobre monitoria.".encode("cp1252"))
            (p / "normas" / "velha.txt").write_text("Art. 1º Monitoria antiga.", encoding="utf-8")
            (p / "catalogo.csv").write_text("arquivo;titulo;situacao\nvelha.txt;V;Revogada\n", encoding="utf-8")
            b = Base(p)
            self.assertEqual([t["titulo"] for t in b.trechos], ["nova"])
            self.assertIn("fictícia", b.trechos[0]["texto"])


class Consulta(unittest.TestCase):
    def test_fluxo_completo(self):
        eventos = perguntar("Qual o limite de trancamentos de curso?")
        tipos = [e["tipo"] for e in eventos]
        self.assertEqual((tipos[0], tipos[-1]), ("fontes", "fim"))
        self.assertIn("999", " ".join(eventos[-1]["avisos"]))
        pedido = ollama_simulado.H.ultimo_pedido
        self.assertFalse(pedido["think"])
        self.assertEqual(pedido["options"]["num_ctx"], 8192)
        tamanho = sum(len(m["content"]) for m in pedido["messages"])
        self.assertLess(tamanho / main.CHARS_POR_TOKEN, 8192 - config.NUM_PREDICT)

    def test_raciocinio_separado_e_descartado(self):
        ollama_simulado.H.capacidades = ["completion", "thinking"]
        ollama_simulado.H.partes = [{"thinking": "Let me think"}, {"content": "Resposta."}]
        try:
            eventos = perguntar("trancamento de curso")
            self.assertTrue(ollama_simulado.H.ultimo_pedido["think"])
            self.assertEqual("".join(e["texto"] for e in eventos if e["tipo"] == "texto"), "Resposta.")
            self.assertNotIn("Let me think", json.dumps(eventos))
        finally:
            ollama_simulado.H.capacidades, ollama_simulado.H.partes = ["completion"], None

    def test_raciocinio_que_escapa_e_apagado(self):
        ollama_simulado.H.partes = [{"content": "So the answer is"}, {"content": "</think>\n\n"},
                                    {"content": "Resposta."}]
        try:
            eventos = perguntar("trancamento de curso")
            tela = ""
            for e in eventos:
                if e["tipo"] == "texto":
                    tela += e["texto"]
                elif e["tipo"] == "substituir":
                    tela = e["texto"]
            self.assertEqual(tela, "Resposta.")
        finally:
            ollama_simulado.H.partes = None

    def test_trancamento_leva_regra_e_excecao(self):
        for q in ("É possível fazer trancamento de curso depois que termina o período?",
                  "posso trancar o curso fora do prazo?"):
            fontes = perguntar(q)[0]["fontes"]
            self.assertTrue(any(125 in f["arts"] for f in fontes))
            self.assertTrue(any(f["titulo"].startswith("IN 1731344") and "requerer o trancamento"
                                in " ".join(f["texto"].split()) for f in fontes), q)

    def test_mascara_dados_e_log_minimizado(self):
        perguntar("Estudante CPF 123.456.789-00, matrícula 2021012345, pede trancamento.")
        enviado = ollama_simulado.H.ultimo_pedido["messages"][1]["content"]
        self.assertNotIn("123.456.789-00", enviado)
        self.assertNotIn("2021012345", enviado)
        log = (config.LOGS_DIR / "auditoria.jsonl").read_text(encoding="utf-8")
        self.assertNotIn("pede trancamento", log)
        self.assertIn('"status": "concluida"', log)

    def test_demanda_longa_recusada(self):
        r = cliente.post("/api/perguntar", json={"pergunta": "a" * 5000}, headers=entrar())
        self.assertEqual(r.status_code, 413)

    def test_ollama_desligado(self):
        antigo, config.OLLAMA_URL = config.OLLAMA_URL, "http://127.0.0.1:1"
        try:
            self.assertEqual(perguntar("trancamento de curso")[-1]["tipo"], "erro")
        finally:
            config.OLLAMA_URL = antigo


if __name__ == "__main__":
    unittest.main()
