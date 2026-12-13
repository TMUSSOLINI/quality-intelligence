# Dia 01 — LLMs e engenharia de prompts

Concluído em 13/12/2026. Curso Google Introduction to Large Language Models concluído, com badge informado pelo aluno.

## Conceitos estudados
LLMs, Zero-shot, Few-shot, engenharia de prompts, Fine-tuning, RAG e agentes.

## Materiais complementares
- [LLM Crash Course](https://developers.google.com/machine-learning/crash-course/llm?hl=pt-br)
- [Prompt engineering](https://cloud.google.com/discover/what-is-prompt-engineering?hl=pt-br)
- [Modelos generativos](https://developers.google.com/machine-learning/gan/generative?hl=pt-br)
- [What is generative AI?](https://blog.google/inside-google/googlers/ask-a-techspert/what-is-generative-ai/)

## Avaliações do aluno
Inicial: 7/10. Recuperação: 9,5/10.

## Experimento de prompts
Regra fictícia: O sistema deve permitir o cadastro de usuários maiores de 18 anos. O e-mail deve ser único e a senha deve possuir pelo menos oito caracteres.

### Prompt 1 — Zero-shot simples
Gere cenários de testes para a seguinte regra de negócio: [regra acima].

### Prompt 2 — Zero-shot estruturado
Atue como QA Engineer. Analise a regra de negócio e gere cenários positivos, negativos e de valores-limite. Informe título, dados de entrada e resultado esperado. Não invente requisitos. [Regra acima].

### Prompt 3 — Few-shot
Atue como QA Engineer. Analise a regra de negócio e gere cenários positivos, negativos e de valores-limite. [Regra acima]. Utilize os exemplos abaixo como referência:

CT01 — Validar idade de 19 anos. Dados de entrada: idade de 19 anos, e-mail único e senha válida. Resultado esperado: cadastro realizado com sucesso.

CT02 — Validar idade de 17 anos. Dados de entrada: idade de 17 anos, e-mail único e senha válida. Resultado esperado: cadastro bloqueado.

Gere todos os cenários necessários para cobrir as regras de negócio, seguindo o padrão dos exemplos. Não invente requisitos.

## Resultados
| Critério (0–5) | P1 | P2 | P3 |
|---|---:|---:|---:|
| Cobertura | 5 | 5 | 5 |
| Valores-limite | 5 | 5 | 5 |
| Padronização | 4 | 5 | 5 |
| Clareza | 5 | 5 | 5 |
| Ausência de requisitos inventados | 4 | 5 | 5 |
| Total | 23/25 | 25/25 | 25/25 |
| Cenários funcionais | 10 | 12 | 11 |

Os três cobriram as três regras explícitas. P1 incluiu mensagens de erro sugeridas; P2 organizou por categoria e forneceu senhas concretas; P3 seguiu os exemplos e incluiu validação integrada. As notas são avaliações qualitativas das respostas, não notas do aluno. Uma execução por prompt e formatos diferentes não comprovam superioridade geral.

## Entrega do projeto
Visão, público-alvo, backlog, MoSCoW, metas de IA e diretrizes consolidados. Critérios de aceitação, RNFs e DoD específicos permanecem variáveis.

## Próximo dia
Prompts profissionais, contexto, restrições, respostas JSON e primeiros prompts reutilizáveis do produto.
