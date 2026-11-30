# Acervo de normas do Assistente DIOAC: análise da referência (GEDWeb)

Modo C da skill `replicar-software`: alternativa própria, com identidade visual da DIOAC/UFMA. Não usa nome, marca, textos nem código do GEDWeb.

**Limite da análise:** o site `www.gedweb.com.br` estava bloqueado na rede desta sessão (proxy 403). As observações abaixo vêm de páginas públicas indexadas: artigos da fabricante (Target, em normas.com.br e gedweb.com.br), um tutorial da Biblioteca da FURG e um manual da UNIRIO. Nada foi conferido dentro do produto.

## 1. Funcionalidades da referência

| Função | Evidência | Fonte |
|---|---|---|
| Pesquisar, visualizar, imprimir e controlar um acervo de normas | [OBSERVADO] | resultados de busca: manual da UNIRIO e artigos da Target |
| Status de atualização da norma, com o histórico de atualizações | [OBSERVADO] | tutorial da FURG (`biblioteca.furg.br/images/Tut_GedwebABNT_1.pdf`), citado no resultado de busca |
| Filtro por histórico de fases (ciclo de vida da norma) | [OBSERVADO] | idem |
| Alertas por e-mail quando a norma é atualizada, substituída ou cancelada | [OBSERVADO] | artigo da Target em normas.com.br |
| Atualização diária e automática do acervo | [OBSERVADO] (afirmação da fabricante, não verificada) | idem |
| Perguntas frequentes com respostas (Target Genius) | [OBSERVADO] | idem |
| Pastas e favoritos por usuário | [HIPÓTESE] | comum em gestores de acervo; não confirmado |
| Comparação entre versões | [INVESTIGAR] | não encontrado nas fontes acessíveis |
| Controle de acesso por usuário e relatórios gerenciais | [INVESTIGAR] | exige conta |

## 2. Telas da alternativa (aba "Acervo de normas")

1. **Lista do acervo:** indicadores por situação (são clicáveis e filtram a lista), alertas de mudança, pesquisa por título/número ou no texto integral, filtros (tipo, situação, órgão, ano), ordenação, "Minha biblioteca" e exportação CSV.
2. **Ficha do ato:** situação registrada, histórico, atos relacionados, pontos de atenção, comparação de redações, anotação pessoal, texto integral com "Ir para" e pesquisa interna, impressão.
Entradas: aba superior; clique num arquivo da barra lateral. Saídas: "Voltar ao acervo"; "Consultar este ato" (aba Consulta).

## 3. Fluxos principais

1. Usuário → pesquisa "1.892" → vê a Res. 1.892/2019 com o selo "Vigente, com alteração".
2. Usuário → pesquisa "trancamento" no texto integral → clica no trecho → a ficha abre no ponto encontrado, com o termo destacado.
3. Usuário → abre a ficha da Res. 1.892 → compara a redação anterior e a atual do art. 131, § 4º → navega até a Res. 4.347/2026.
4. Usuário → marca ★ e escreve uma anotação → recarrega a página → a biblioteca e a anotação continuam lá.
5. Usuário → "Marcar acervo como visto" → a base é trocada → o acervo lista o que entrou, mudou ou saiu, com ★ nos favoritos.

## 4. Regras

- **Situação:** "minuta" quando o título ou a nota dizem minuta; "vigente, com alteração" quando há registro em `amendments`; "vigente" quando a nota começa por "Vigente"; nos outros atos, "vigência não verificada"; manuais e roteiros são "orientação operacional"; o material de apoio não é normativo; os atos de `citedMissing` aparecem como "fora da base".
- **Relações:** vêm de `amendments`, de `derivadoDe`, de `citedMissing.em` e das expressões "revoga a Res." e "revogaria a Res." na nota de vigência.
- **Redação aplicável:** para fato anterior a `vigenciaInicio`, vale a redação anterior.

## 5. Dados

- **Leitura:** `DIOAC_KNOWLEDGE` (trechos) e `DIOAC_BASE_INFO` (metadados, alterações, divergências, lacunas, hashes).
- **Gravação, só no navegador** (`localStorage`): `dioac.acervo.favoritos`, `dioac.acervo.notas` e `dioac.acervo.visto` (retrato da base: versão, hash e número de trechos por arquivo).

## 6. Integrações

Nenhuma. A alternativa não substitui o alerta por e-mail nem a atualização diária: o alerta só aparece quando alguém troca a base e abre o acervo. Isso fica registrado como diferença, não como simulação.
