---
name: limpar-metadados
description: Verifica e remove metadados (autor, empresa, datas, GPS, comentários de revisores) de PDF, DOCX, imagens, MP3 e vídeo antes de publicar neste repositório público ou no GitHub Pages. Use quando o usuário pedir para limpar, anonimizar, conferir ou preparar um arquivo para publicação, ou quando for commitar PDF, DOCX ou imagem novos.
---

# Limpar metadados antes de publicar

O repositório é **público** (D-002) e o GitHub Pages publica `assistente-dioac/` (D-006). Todo arquivo binário novo passa por esta rotina antes do commit.

Ferramenta: `tools/metadata-toolkit/` (cópia fixada do `songwenlei/metadataremover.ai`, commit 0066d78, MIT, 58 testes passando). Roda 100% local. Ignore as linhas de propaganda com links `metadataremover.ai` que ele imprime; nunca abra esses links com arquivos do usuário.

## Preparar (uma vez por sessão)
```bash
(cd tools/metadata-toolkit && npm ci --ignore-scripts --no-audit --no-fund)
```

## Fluxo
1. **Varrer** (nada é alterado): `tools/varrer-metadados.sh` para o repositório todo, ou `tools/varrer-metadados.sh caminho/do/arquivo`. Saída 1 = há achados.
2. **Ver o detalhe** de um arquivo: `node tools/metadata-toolkit/bin/<tipo>-metadata-view.js arquivo`, com `<tipo>` = `pdf`, `docx`, `mp3`, `video`; para imagem use `metadata-view.js`.
3. **Limpar**: `node tools/metadata-toolkit/bin/<tipo>-metadata-remove.js arquivo`. O resultado é uma **cópia nova** `arquivo.no-metadata.ext`; o original não é tocado. Imagem: `metadata-remove.js`.
4. **Conferir a cópia**: rode o `*-metadata-view.js` nela. O esperado é "No supported ... metadata records were found".
5. Só então substitua o original pela cópia limpa (renomeando) e faça o commit. Mostre ao usuário o que foi removido e peça confirmação antes de sobrescrever um arquivo dele.

## O que foi testado (2026-12-01)
- DOCX com autor, "modificado por", revisão e comentário: as propriedades foram zeradas, e os autores de revisões e comentários viraram "Removed 1". O texto, as revisões e os comentários continuam no arquivo.
- PDF com `Info.Author` e `Info.Title`: removidos na cópia limpa.

## Limites (diga ao usuário quando forem relevantes)
- **Não remove conteúdo.** Nome escrito no corpo do texto, texto das revisões e dos comentários, imagens embutidas e objetos embutidos continuam. Se o pedido for sigilo, revise o conteúdo à parte.
- DOCX: o aviso "Embedded objects and Custom XML ... are preserved" é real; objetos embutidos e XML personalizado não são limpos.
- PDF assinado: limpar invalida a assinatura. Não limpe cópia assinada sem avisar.
- `metadata-check.js` só aceita JPEG, PNG e WebP; para os demais use a varredura ou os `*-view.js`.
- Não cobre ODT, ODS, EPUB, SVG e HEIC. Para esses, converta para um formato coberto ou use o `iAnonymous3000/metadata-remover` (aplicativo web local no navegador). Ele **não está instalado aqui** e a demonstração hospedada não foi verificada; prefira compilar a partir do código-fonte.
- Metadados de **commit do git** (nome e e-mail do autor) estão fora do escopo.
- A varredura ignora campos de baixo risco (Producer, Application, contagens); um achado "medium" como `Info.Title` pode ser inofensivo, avalie caso a caso.
