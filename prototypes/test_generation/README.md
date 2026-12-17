# Quality Intelligence — Test Generation Prototype

## 1. Informações gerais

- **Projeto:** Quality Intelligence
- **Módulo:** Test Design — RF-02
- **Versão do protótipo:** 0.1.0
- **Autor:** Thiago Mussolini
- **Data:** 16/12/2026
- **Status:** Protótipo educacional funcional
- **Etapa de aprendizado:** Dia 02 — Prompt Engineering

## 2. Objetivo

Desenvolver um protótipo capaz de gerar prompts dinâmicos para criação de cenários de testes utilizando inteligência artificial, estabelecendo um contrato de saída em JSON e mecanismos de validação das respostas geradas.

O protótipo representa a primeira implementação prática do Quality Intelligence.

## 3. Funcionalidades implementadas

- Geração dinâmica de prompts.
- Utilização de Prompt Templates reutilizáveis.
- Entrada de funcionalidades e regras de negócio pelo terminal.
- Geração de cenários positivos, negativos e de valores-limite.
- Definição de restrições para evitar requisitos inventados.
- Geração manual de respostas utilizando uma LLM.
- Padronização das respostas em JSON.
- Definição de contrato utilizando JSON Schema.
- Validação sintática de arquivos JSON.
- Validação do contrato JSON Schema.
- Validação estrutural das respostas.
- Tratamento de exceções com mensagens detalhadas.

## 4. Tecnologias utilizadas

| Tecnologia                | Finalidade                   |
| ------------------------- | ---------------------------- |
| Python 3.13               | Linguagem de programação     |
| JSON                      | Formato estruturado de dados |
| JSON Schema Draft 2020-12 | Contrato de validação        |
| jsonschema 4.26.0         | Biblioteca de validação      |
| pathlib                   | Manipulação de caminhos      |
| ChatGPT                   | Geração manual de cenários   |
| Git                       | Controle de versão           |
| GitHub                    | Repositório do projeto       |

As tecnologias utilizadas neste protótipo não representam uma decisão definitiva sobre a arquitetura do MVP.

## 5. Estrutura de arquivos

| Arquivo                      | Responsabilidade                |
| ---------------------------- | ------------------------------- |
| prompt_template.md           | Template reutilizável do prompt |
| generate_prompt.py           | Geração dinâmica do prompt      |
| schema.json                  | Contrato válido                 |
| schema_invalid.json          | Massa de contrato inválido      |
| response.json                | Resposta válida gerada pela IA  |
| response_invalid.json        | Massa com estrutura inválida    |
| response_invalid_syntax.json | Massa com sintaxe inválida      |
| validate_response.py         | Validador de respostas          |
| README.md                    | Documentação do protótipo       |

## 6. Instalação de dependências

Caso a biblioteca jsonschema não esteja instalada, execute:

```bash
python -m pip install jsonschema==4.26.0
```

## 7. Instruções de execução

Execute os comandos a partir da raiz do repositório.

### 7.1. Gerar o prompt

```bash
python prototypes/test_generation/generate_prompt.py
```

Informe a funcionalidade e as regras de negócio solicitadas.

### 7.2. Gerar os cenários de teste

1. Copiar o prompt gerado.
2. Enviar o prompt para uma LLM.
3. Copiar a resposta JSON.
4. Salvar a resposta no arquivo response.json.

### 7.3. Validar a resposta

```bash
python prototypes/test_generation/validate_response.py
```

Resultado esperado para uma resposta válida:

```text
JSON Schema validado com sucesso!
Resposta da IA validada com sucesso!
```

## 8. Fluxo de funcionamento

```mermaid
flowchart TD
    A[Regras de negócio] --> B[Prompt Template]
    B --> C[Geração dinâmica do prompt]
    C --> D[LLM - interação manual]
    D --> E[Resposta JSON]
    E --> F[Validação sintática]
    F --> G[Validação do contrato]
    G --> H[Validação estrutural]
    H --> I[Resultado da validação]
```

## 9. Tratamento de exceções

| Exceção           | Responsabilidade                                   | Status                 |
| ----------------- | -------------------------------------------------- | ---------------------- |
| FileNotFoundError | Identificar arquivos inexistentes                  | Implementado e testado |
| JSONDecodeError   | Identificar erros de sintaxe JSON                  | Implementado e testado |
| SchemaError       | Identificar contratos inválidos                    | Implementado e testado |
| ValidationError   | Identificar respostas incompatíveis com o contrato | Implementado e testado |

## 10. Cenários de teste

| ID   | Cenário                                     | Resultado |
| ---- | ------------------------------------------- | --------- |
| CT01 | Validar resposta válida                     | PASS      |
| CT02 | Validar ausência de campo obrigatório       | PASS      |
| CT03 | Validar tipo de dado incorreto              | Pendente  |
| CT04 | Validar valor de enum inválido              | Pendente  |
| CT05 | Validar propriedade adicional não permitida | Pendente  |
| CT06 | Validar sintaxe JSON inválida               | PASS      |
| CT07 | Validar arquivo inexistente                 | PASS      |
| CT08 | Validar contrato JSON Schema inválido       | PASS      |

### Resultado consolidado

- Cenários planejados: 8.
- Cenários executados: 5.
- Cenários aprovados: 5.
- Cenários reprovados: 0.
- Cenários pendentes: 3.
- Percentual de execução: 62,5%.
- Taxa de aprovação dos cenários executados: 100%.

O CT01 foi executado novamente após a implementação dos tratamentos de exceções, apresentando resultado satisfatório.

Os resultados foram obtidos por meio de testes manuais no terminal.

## 11. Limitações conhecidas

- A integração com a LLM ainda é manual.
- Os arquivos de entrada possuem caminhos definidos diretamente no código.
- Não existe tratamento específico de códigos de saída para CI/CD.
- Não existe validação semântica automatizada.
- O contrato permite listas e strings vazias.
- O contrato não verifica duplicidade de identificadores.
- A entrada de regras de negócio pelo terminal é limitada a uma linha.
- Não existe validação de entradas vazias.
- Os testes ainda não estão automatizados.
- A dependência jsonschema ainda não possui arquivo próprio de gerenciamento.

A aprovação estrutural de uma resposta não garante a correção das regras de negócio ou dos resultados esperados.

## 12. Backlog técnico

As atividades abaixo serão retomadas durante a construção do MVP.

| ID     | Atividade                             | Prioridade inicial | Status   |
| ------ | ------------------------------------- | ------------------ | -------- |
| BT-001 | Implementar Exit Codes                | Alta               | Pendente |
| BT-002 | Parametrizar arquivos de entrada      | Alta               | Pendente |
| BT-003 | Executar CT03 — Tipo incorreto        | Alta               | Pendente |
| BT-004 | Executar CT04 — Enum inválido         | Alta               | Pendente |
| BT-005 | Executar CT05 — Propriedade adicional | Alta               | Pendente |
| BT-006 | Executar regressão completa           | Alta               | Pendente |
| BT-007 | Validar campos e listas vazias        | Média              | Pendente |
| BT-008 | Validar duplicidade de IDs            | Média              | Pendente |
| BT-009 | Melhorar tratamento de entradas       | Média              | Pendente |
| BT-010 | Implementar validação semântica       | Alta               | Pendente |
| BT-011 | Gerenciar dependências do projeto     | Média              | Pendente |
| BT-012 | Automatizar testes do validador       | Alta               | Pendente |
| BT-013 | Integrar automaticamente com uma LLM  | Alta               | Pendente |

As prioridades serão revisadas durante a definição da arquitetura do MVP.

## 13. Conhecimentos adquiridos

- Large Language Models.
- Prompt Engineering.
- Zero-shot Prompting.
- Few-shot Prompting.
- Prompt Templates.
- Variáveis dinâmicas.
- Structured Outputs.
- JSON Schema.
- Validação sintática, estrutural e semântica.
- Tratamento de exceções em Python.
- Testes positivos, negativos e de regressão.
- Avaliação de respostas geradas por inteligência artificial.

## 14. Decisão sobre a metodologia de desenvolvimento

Em 16/12/2026, foi aprovada a reorganização do planejamento de estudos em três fases.

### Fase 01 — Formação em Inteligência Artificial

Concluir os seis primeiros cursos do roadmap, priorizando conhecimento, exercícios educacionais e obtenção das credenciais disponíveis.

### Fase 02 — Construção do MVP

Retomar o desenvolvimento do Quality Intelligence, revisar sua arquitetura e implementar as funcionalidades priorizadas utilizando os conhecimentos adquiridos.

### Fase 03 — MCP

Realizar o curso de Model Context Protocol da Hugging Face e integrar o Quality Intelligence aos requisitos aplicáveis do curso.

O desenvolvimento deste protótipo será temporariamente interrompido após a documentação e o versionamento.

Nenhuma funcionalidade existente deverá ser descartada sem avaliação técnica.

## 15. Custos

O desenvolvimento deste protótipo não exigiu contratação adicional de APIs de inteligência artificial.

A geração das respostas foi realizada manualmente.

## 16. Histórico de versões

| Versão | Data       | Descrição                                                                        |
| ------ | ---------- | -------------------------------------------------------------------------------- |
| 0.1.0  | 16/12/2026 | Primeira implementação do protótipo de geração e validação de cenários de teste. |
