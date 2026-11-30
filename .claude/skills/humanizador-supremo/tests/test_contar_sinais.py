"""Testes do contador. Rodar: python3 -m unittest discover -s .claude/skills/humanizador-supremo/tests"""

import importlib.util
import unittest
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "contar_sinais", Path(__file__).resolve().parent.parent / "scripts" / "contar_sinais.py"
)
cs = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(cs)

SLOP = (
    "No mundo atual, a contabilidade deixou de ser burocracia e se tornou estratégia. "
    "É importante ressaltar que não é apenas sobre impostos, é sobre decisões. "
    "Estaremos enviando o relatório, garantindo transparência. Espero que ajude!"
)

LIMPO = (
    "A contabilidade dá ao dono da empresa os números de que ele precisa para decidir. "
    "Enviaremos o relatório na sexta."
)


class TestContador(unittest.TestCase):
    def test_detecta_sinais_fortes(self):
        s = cs.analisar(SLOP)["sinais"]
        for nome in ("moldura-abertura", "contraste-deixou-de-ser", "anuncio-importancia",
                     "contraste-nao-X-e-Y", "gerundismo", "gerundio-arremate", "chatbot"):
            self.assertIn(nome, s, nome)

    def test_texto_limpo_sem_sinais(self):
        self.assertEqual(cs.analisar(LIMPO)["sinais"], {})

    def test_densidade_cai_depois_da_revisao(self):
        self.assertGreater(cs.analisar(SLOP)["pontos_por_mil_palavras"],
                           cs.analisar(LIMPO)["pontos_por_mil_palavras"])

    def test_invisiveis(self):
        r = cs.analisar("texto​com﻿marcas")
        self.assertEqual(r["invisiveis"].get("ZERO WIDTH SPACE"), 1)
        self.assertEqual(r["invisiveis"].get("BOM / ZERO WIDTH NO-BREAK SPACE"), 1)

    def test_ignora_codigo(self):
        r = cs.analisar("Texto normal.\n\n```\nx = a — b  # vale ressaltar\n```\n")
        self.assertEqual(r["sinais"], {})

    def test_ritmo_uniforme_gera_aviso(self):
        frase = "O sistema processa os dados da empresa toda manhã. "
        r = cs.analisar(frase * 8)
        self.assertTrue(any("uniforme" in a for a in r["avisos"]))

    def test_nao_altera_arquivo(self):
        # o módulo não expõe nenhuma função de escrita
        self.assertFalse(any(n.startswith(("limpar", "escrever", "gravar")) for n in dir(cs)))


if __name__ == "__main__":
    unittest.main()
