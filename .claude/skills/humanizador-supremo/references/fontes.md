# Fontes, créditos e o que veio de cada uma

Esta skill é uma síntese própria. Os textos foram reescritos; os trechos adaptados vêm de repositórios com licença MIT, cujos avisos de copyright estão nos repositórios originais. Lista de repositórios tirada do catálogo "ai-text-humanization-repositories" enviado pelo usuário em 2026-11-30. Repositórios clonados e lidos na mesma data.

| Repositório | Licença | O que esta skill aproveitou |
|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | MIT | Base de quase todos os outros: padrões do guia *Signs of AI writing* da Wikipédia, organizados do mais forte ao mais fraco; a ideia de editar para o leitor, não para o detector. |
| [afonsolelis/humanizer](https://github.com/afonsolelis/humanizer) | MIT | Adaptação ao português dos padrões; seção de texto acadêmico e técnico (verbo calibrado à evidência, endereço da afirmação, adjetivo trocado pelo fato, passiva com "se" legítima); lista de sinais do `scripts/contar-sinais.py`, base do nosso `contar_sinais.py`. |
| [ViniciusStanula/Zero-Lero](https://github.com/ViniciusStanula/Zero-Lero) | MIT | Princípio "densidade é o sinal, não a ocorrência"; calibração contra corpus humano (~24 mil palavras de blogs pt-BR anteriores a 2022); as sete formas do contraste encenado; parágrafo curto uniforme como sinal estrutural; registro errado para o público; espontaneidade fabricada; pontuação 1–10 em cinco dimensões. |
| [msigor/humanizer-br](https://github.com/msigor/humanizer-br) | MIT | Sinais agrupados por força da evidência (forte, médio, fraco); ritmo e pontuação como sinal. A afirmação de que pontuação escassa é o "marcador mais confiável" não foi verificada aqui e entrou como evidência discutida. |
| [AndreAlmeidaDC/humanizador](https://github.com/AndreAlmeidaDC/humanizador) | MIT (declarada no README e no metadata.json; o repositório não tem arquivo LICENSE) | Modos leve, padrão, forte e seguro-factual; formatos de saída; contrato de fidelidade; tratamento cuidadoso de caracteres invisíveis (medir antes, preservar os que têm função); recusa explícita de prometer indetectabilidade. |
| [gbbarcelos/humanizer-ptBr](https://github.com/gbbarcelos/humanizer-ptBr) | MIT | Ressalva de que as listas de vocabulário foram estudadas em inglês, então em português a estrutura pesa mais; conferência de CPF, datas e números de processo. |
| [opaulomarcondes/humanizador-pt](https://github.com/opaulomarcondes/humanizador-pt) | MIT | Fluxo em passagens sucessivas com auditoria crítica ("isto ainda soa como IA?") antes da versão final. A regra dele de eliminar todo travessão foi suavizada aqui (vale a voz do autor e a norma do gênero). |
| [arkanums/humanizar](https://github.com/arkanums/humanizar) | MIT | Variante pt-PT: brasileirismos como sinal no texto europeu; casos de avaliação que conferem o que precisa sair e os fatos que precisam ficar. |
| [ofershap/ai-humanizer](https://github.com/ofershap/ai-humanizer) | MIT | Prevenir na origem, ao redigir, em vez de só consertar depois. |
| [Jeeeff/pt-br-humanizer](https://github.com/Jeeeff/pt-br-humanizer) | sem licença declarada | Só consultado. Nenhum texto copiado. |

## Problemas encontrados nas fontes (e como foram tratados)

- O exemplo 4 do Zero-Lero troca "por tempo limitado" por "até domingo (30/11)" e acrescenta categorias de produto que não estavam no original, contrariando a regra da própria skill de nunca alterar fatos. Aqui os exemplos foram refeitos sem inventar dados.
- As fontes divergem sobre o travessão: umas mandam eliminar todos, outras tratam como sinal fraco. Adotado: fraco sozinho, médio em série, e a voz do autor prevalece.
- Nenhuma fonte apresenta evidência de que reescrita engane detectores de forma estável. O próprio blader/humanizer e o AndreAlmeidaDC/humanizador dizem que esse não é o objetivo.

## Repositórios do catálogo que não são skills

O catálogo também lista humanizadores em app (StealthHumanizer, text-humanizer, humanize-text, AI-Text-Humanizer-App), detectores (sloptotal, AITextJury, TraceZero) e pesquisa (DetectGPT, Fast-DetectGPT, Binoculars, RAID, HC3). Não foram incorporados: são aplicações ou modelos que exigem servidor, GPU ou chave de API, e não instruções para o agente.
