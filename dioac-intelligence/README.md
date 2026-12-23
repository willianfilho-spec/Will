# DIOAC Intelligence: protótipo local (etapa 1)

Assistente da DIOAC/PROEN que roda no próprio computador: navegador → FastAPI → busca na base (BM25) → Ollama (Qwen3 4B).
Nada é enviado a serviços externos durante o uso. A internet só é necessária para instalar.

## Antes de usar com demandas reais

A **Res. 374/2025-CONSAD** (Política de IA da UFMA) se aplica a este projeto. Confira no ato oficial:

- art. 8º, III: algoritmos de IA de terceiros (o Qwen3 é um) só com validação e autorização da unidade de TI;
- art. 9º, V: vedado usar sistema de IA não avaliado ou não autorizado com dados protegidos ou pessoais;
- art. 9º, VIII: a interação deve informar claramente que há IA (a tela já informa);
- art. 14: avaliação preliminar de risco, preferencialmente durante testes e homologação.

Até a autorização: testes só com normas públicas e casos fictícios.

## Instalar (Windows 11)

Pré-requisitos: Python 3.10 ou mais novo, Ollama aberto e o modelo baixado (`ollama pull qwen3:4b`).

1. Copie esta pasta para `C:\DIOAC_INTELLIGENCE`.
2. Execute `instalar.bat` (instala as dependências e cria o primeiro usuário).
3. Execute `iniciar.bat` e abra http://127.0.0.1:8000.

Para desativar os recursos de nuvem do Ollama: `setx OLLAMA_NO_CLOUD 1`, depois feche o Ollama pelo ícone da bandeja e abra de novo.

## Iniciar junto com o Windows

Execute `ativar_inicio_automatico.bat` (duplo clique). O sistema passa a abrir quando você entrar no Windows, com a janela minimizada, e o navegador abre quando o servidor estiver pronto. Para desfazer: `desativar_inicio_automatico.bat`.
Ele inicia no seu logon, não antes dele. O Ollama também precisa estar ativo na inicialização (Gerenciador de Tarefas → Aplicativos de inicialização).

## Acesso pela rede (somente com autorização da STI/UFMA)

PowerShell como administrador:

    New-NetFirewallRule -DisplayName "DIOAC Intelligence" -Direction Inbound -Protocol TCP -LocalPort 8000 -RemoteAddress LocalSubnet -Profile Domain,Private -Action Allow

Depois execute `iniciar_rede.bat`. Cada servidor tem o seu usuário (`criar_usuario.bat`).
**Limite desta etapa:** não há HTTPS, então a senha trafega sem criptografia. Para uso permanente, a STI precisa publicar atrás de HTTPS.
Não exponha a porta 11434.

## Documentos

A base inicial (`knowledge_base/base_publica.json`) vem do Assistente DIOAC deste repositório.
Para acrescentar documentos (.pdf, .docx, .md, .txt), coloque-os em `knowledge_base/normas`, `resolucoes`, `manuais` ou `procedimentos` e reinicie.

Para informar a vigência, copie `catalogo.exemplo.csv` para `catalogo.csv`. Sem ficha, o documento aparece como "Vigência não verificada".
Situação iniciada por "Revogad" tira o documento da busca. PDF digitalizado precisa de OCR antes.

Essas pastas estão no `.gitignore`: o repositório é público. Não coloque documentos com dados pessoais.

## Registro e privacidade

`logs/auditoria.jsonl` guarda data, usuário, fontes, avisos, tempo, tokens e o hash da resposta, **sem o texto**.
Para guardar o texto (só com autorização): variável `DIOAC_REGISTRAR_CONTEUDO=1`.
CPF, e-mail e matrícula em formatos comuns são mascarados. Nomes de pessoas **não** são detectados.

## Ajustes (variáveis de ambiente)

| Variável | Padrão | Para quê |
|---|---|---|
| `DIOAC_MODELO` | `qwen3:4b-instruct` se instalado, senão `qwen3:4b` | outro modelo instalado |
| `DIOAC_NUM_CTX` | `8192` | janela de contexto |
| `DIOAC_MAX_TRECHOS` | `7500` | caracteres de documentos por pergunta (menos = mais rápido) |
| `DIOAC_NUM_PREDICT` | `1400` | tamanho máximo da resposta, em tokens |
| `DIOAC_RESERVA_RACIOCINIO` | `2000` | tokens extras para modelos que sempre raciocinam (o raciocínio não é exibido) |

Recomendado: `ollama pull qwen3:4b-instruct`. O `qwen3:4b` raciocina antes de responder, o que é lento em CPU.

`knowledge_base/remissoes.json` lista temas em que certos trechos (regra e exceção) sempre acompanham a pergunta.
A DIOAC deve revisar e ampliar essa lista.

## Testes

    .venv\Scripts\python.exe -m unittest discover -s tests

Usam um Ollama simulado. **A qualidade e a velocidade com o modelo real ainda precisam ser medidas neste computador.**

## Limitações conhecidas

- Busca só lexical: encontra palavras, não sinônimos. A busca semântica é o próximo passo.
- A conferência automática só verifica números de artigos e de atos. Não verifica se a interpretação está certa.
- Sem memória de conversa; uma resposta por vez.
- A vigência vem das fichas da base e não é consultada em fonte oficial.
