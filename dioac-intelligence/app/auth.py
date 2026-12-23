"""Usuários e sessões.

Cadastro:  python -m app.auth adicionar NOME
Remoção:   python -m app.auth remover NOME
"""
import getpass
import hashlib
import hmac
import json
import secrets
import sys
import time

from . import config

SESSAO_SEGUNDOS = 8 * 3600
_sessoes: dict[str, tuple[str, float]] = {}
_falhas: dict[str, list[float]] = {}


def _arquivo():
    return config.DADOS_DIR / "usuarios.json"


def carregar() -> dict:
    try:
        return json.loads(_arquivo().read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


def _hash(senha: str, sal: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", senha.encode(), bytes.fromhex(sal), 600_000).hex()


def salvar_usuario(nome: str, senha: str) -> None:
    if len(senha) < 8:
        raise ValueError("A senha precisa ter pelo menos 8 caracteres.")
    usuarios = carregar()
    sal = secrets.token_hex(16)
    usuarios[nome.strip().lower()] = {"sal": sal, "hash": _hash(senha, sal)}
    config.DADOS_DIR.mkdir(parents=True, exist_ok=True)
    _arquivo().write_text(json.dumps(usuarios, indent=1), encoding="utf-8")


def bloqueado(chave: str) -> bool:
    agora = time.time()
    _falhas[chave] = [t for t in _falhas.get(chave, []) if agora - t < 300]
    return len(_falhas[chave]) >= 5


def entrar(nome: str, senha: str, origem: str) -> str | None:
    nome = nome.strip().lower()
    u = carregar().get(nome)
    # calcula o hash mesmo sem usuário, para não revelar quais nomes existem
    calculado = _hash(senha, u["sal"] if u else "00" * 16)
    if not u or not hmac.compare_digest(calculado, u["hash"]):
        _falhas.setdefault(origem, []).append(time.time())
        return None
    token = secrets.token_urlsafe(32)
    _sessoes[token] = (nome, time.time() + SESSAO_SEGUNDOS)
    return token


def usuario_da_sessao(token: str) -> str | None:
    nome, expira = _sessoes.get(token, (None, 0))
    if not nome or time.time() > expira or nome not in carregar():
        _sessoes.pop(token, None)
        return None
    return nome


def sair(token: str) -> None:
    _sessoes.pop(token, None)


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] not in {"adicionar", "remover", "existe"}:
        sys.exit(__doc__)
    acao = sys.argv[1]
    if acao == "existe":
        sys.exit(0 if carregar() else 1)
    nome = (sys.argv[2] if len(sys.argv) > 2 else input("Nome de usuário: ")).strip().lower()
    if not nome:
        sys.exit("Nome vazio.")
    if acao == "remover":
        usuarios = carregar()
        if usuarios.pop(nome, None) is None:
            sys.exit("Usuário não encontrado.")
        _arquivo().write_text(json.dumps(usuarios, indent=1), encoding="utf-8")
        print("Removido.")
        return
    senha = getpass.getpass("Senha (mínimo 8 caracteres, não aparece na tela): ")
    if senha != getpass.getpass("Repita a senha: "):
        sys.exit("As senhas não conferem.")
    try:
        salvar_usuario(nome, senha)
    except ValueError as e:
        sys.exit(str(e))
    print(f"Usuário '{nome}' cadastrado.")


if __name__ == "__main__":
    main()
