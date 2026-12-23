"""Imita o Ollama para testar a API e a tela sem o modelo. NÃO gera respostas reais."""
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TEXTO = ("[RESPOSTA SIMULADA: não há modelo neste ambiente]\n\n"
         "Esta frase só demonstra a transmissão em partes e a indicação de fonte [1]. "
         "Para testar a conferência automática, ela cita um artigo inexistente: art. 999.")


class H(BaseHTTPRequestHandler):
    ultimo_pedido: dict = {}
    capacidades = ["completion"]
    partes = None  # testes podem trocar as mensagens devolvidas

    def log_message(self, *a):
        pass

    def _json(self, obj):
        self.wfile.write((json.dumps(obj) + "\n").encode())
        self.wfile.flush()

    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self._json({"models": [{"name": "qwen3:4b"}]})

    def do_POST(self):
        pedido = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/api/show":
            self.send_response(200)
            self.end_headers()
            return self._json({"capabilities": H.capacidades})
        H.ultimo_pedido = pedido
        self.send_response(200)
        self.end_headers()
        for m in H.partes or [{"content": p + " "} for p in TEXTO.split(" ")]:
            self._json({"message": m, "done": False})
            time.sleep(0.02)
        self._json({"done": True, "done_reason": "stop", "prompt_eval_count": 0,
                    "eval_count": 0, "eval_duration": 0})


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 11434), H).serve_forever()
