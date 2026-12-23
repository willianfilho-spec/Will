"""Configuração. Cada valor pode ser trocado por variável de ambiente."""
import os
from pathlib import Path
from urllib.parse import urlparse

RAIZ = Path(__file__).resolve().parent.parent
BASE_DIR = Path(os.getenv("DIOAC_BASE", RAIZ / "knowledge_base"))
DADOS_DIR = Path(os.getenv("DIOAC_DADOS", RAIZ / "data"))
LOGS_DIR = Path(os.getenv("DIOAC_LOGS", RAIZ / "logs"))

OLLAMA_URL = os.getenv("DIOAC_OLLAMA", "http://127.0.0.1:11434").rstrip("/")
MODELO = os.getenv("DIOAC_MODELO", "qwen3:4b")
NUM_CTX = int(os.getenv("DIOAC_NUM_CTX", "8192"))
NUM_PREDICT = int(os.getenv("DIOAC_NUM_PREDICT", "1400"))
TEMPERATURA = float(os.getenv("DIOAC_TEMPERATURA", "0.1"))
PENSAR = os.getenv("DIOAC_PENSAR", "0") == "1"  # raciocínio do Qwen3: muito lento em CPU
# menos trechos = resposta mais rápida em CPU
MAX_TRECHOS_CHARS = int(os.getenv("DIOAC_MAX_TRECHOS", "7500"))
MAX_PERGUNTA = int(os.getenv("DIOAC_MAX_PERGUNTA", "4000"))
# Por padrão a auditoria NÃO guarda o texto de perguntas e respostas (LGPD: minimização)
REGISTRAR_CONTEUDO = os.getenv("DIOAC_REGISTRAR_CONTEUDO", "0") == "1"


def validar_local() -> None:
    """Garante execução local: recusa Ollama remoto e modelos de nuvem."""
    if urlparse(OLLAMA_URL).hostname not in {"127.0.0.1", "localhost", "::1"}:
        raise RuntimeError(f"DIOAC_OLLAMA deve apontar para este computador, não para {OLLAMA_URL}")
    if MODELO.endswith(("-cloud", ":cloud")):
        raise RuntimeError(f"Modelo de nuvem não permitido: {MODELO}")
