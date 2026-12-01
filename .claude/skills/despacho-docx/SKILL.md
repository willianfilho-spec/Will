---
name: despacho-docx
description: Gera ou ajusta despacho, parecer ou minuta em DOCX com observações como comentários e alterações rastreadas, sem Word, usando o plugin docx-editor. Use quando o usuário pedir despacho com observações, minuta com trilha de alterações, parecer comentado ou revisão de um DOCX com comentários.
---

# Despacho com observações (DOCX)

Base: plugin `docx-editor` (pablospe, 0.9.0, MIT; ver `.claude/skills/TERCEIROS.md`). Para a API completa carregue também a skill `docx-editor:docx`.

## Preparar (o pacote não persiste entre sessões)
```bash
python3 -m venv .venv-docx && .venv-docx/bin/pip install -q "docx-editor[create]==0.9.0"
```
`.venv-docx/` já está no `.gitignore` da raiz e não deve ser commitado.

## Fluxo
1. **Nunca edite o original.** Abra o arquivo, edite e salve com outro nome (`..._com-observacoes.docx`).
2. Se o despacho for novo, crie o texto-base com `python-docx` e só então aplique as observações.
3. Identifique o trecho com `doc.find_text("texto exato")` ou `doc.list_paragraphs()` (cada parágrafo tem referência `P3#a7b2`). Nunca monte XML à mão.
4. Observação **sem mudar o texto**: comentário ancorado no trecho. Mudança de texto: `doc.replace(achado, "novo texto", note="motivo")`; a nota vira comentário na revisão. Para vários ajustes use `batch_edit()`, que valida tudo antes.
5. Use um `author=` que o usuário aprovar (ex.: o cargo ou "Revisão"), nunca o nome de uma pessoa sem pedido.
6. Confira: reabra o arquivo, `doc.list_revisions()`, e confirme que o texto original não foi apagado sem trilha.
7. Se o arquivo for **publicado** neste repositório, rode a skill `limpar-metadados`: o `author=` das revisões e comentários vira "Removed 1" na cópia limpa, e as revisões continuam.

## Exemplo mínimo (testado em 2026-12-01)
```python
from docx_editor import Document
with Document.open("minuta.docx", author="Revisão") as doc:
    doc.replace(doc.find_text("30 dias"), "60 dias", note="conferir o prazo na norma")
    doc.save("minuta_com-observacoes.docx")
```

## Limites
- Não edita cabeçalho, rodapé, notas de rodapé nem caixas de texto. Avise o usuário se a observação cair nessas áreas.
- Não faz redação (remoção definitiva de conteúdo): a trilha preserva o texto antigo. Para sigilo, não use este fluxo.
- Documento com "Restringir edição" é recusado pela biblioteca; não contorne.
- Citação de norma, prazo ou artigo dentro da observação deve ser conferida em fonte oficial (por exemplo, o MCP `Lei_vigente` para leis federais). Não invente.
- Teste de abertura no Word real não foi feito; só a inspeção do XML.
