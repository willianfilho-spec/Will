# ManualFácil — protótipo de editor de manuais

Aplicativo estático, sem instalação para quem o acessa pelo navegador. O modelo inicial é uma reconstrução inspirada no PDF do Guia SIGAA fornecido pelo usuário; o protótipo **não importa nem reconstrói PDFs automaticamente**, e não contém todas as páginas do guia original. O logotipo de exemplo foi extraído do arquivo fornecido; a tela acadêmica é uma ilustração e deve ser substituída antes de publicar.

## Uso local para desenvolvimento

```sh
python3 -m http.server 8080 --bind 0.0.0.0
# Acesse /manual-facil/
```

## Recursos

- Capa, sumário automático e páginas de procedimentos com passos, quadro de destaque e imagem.
- Cores e logotipo reutilizados; inclusão, reordenação e exclusão de páginas; prévia A4.
- Projeto salvo automaticamente no IndexedDB do navegador, sem enviar conteúdo ao servidor. O armazenamento pode ser apagado pelo navegador; faça cópias com **Baixar projeto** e restaure com **Abrir projeto**.
- **Exportar PDF** abre a impressão do navegador. Escolha “Salvar como PDF”, A4, margens “Nenhuma” e ative “Gráficos de fundo”; desative cabeçalhos e rodapés do navegador. O arquivo gerado não é editável como projeto: guarde também o JSON.
- Aviso e bloqueio da impressão se a verificação detectar conteúdo que transborda. A verificação é uma ajuda, não garantia: revise todas as páginas do PDF, imagens, quebras e configurações de impressão.

## Limites

Não há conversão automática do PDF enviado, OCR, colaboração, versionamento ou sincronização entre dispositivos. A distribuição de conteúdo em páginas é manual; para textos longos, crie outra página. Confira dados, normas, direitos de uso das imagens e informações pessoais em capturas antes de publicar. Fontes dependem do navegador/sistema; o resultado pode variar entre navegadores e impressoras PDF. O projeto permanece apenas no dispositivo, sujeito às políticas e limites do navegador.

### Testes de fluxo

`node tools/verificar-fluxos/verificar.mjs tools/verificar-fluxos/manual-facil.json` (requer Playwright e Chromium conforme documentação do verificador).
