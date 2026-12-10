# Princípios semânticos

[Portal](../README.MD) · [Primeiros passos](../primeiros-passos.md) · [Conceitos](../conceitos.md) · [Tarefas](../tarefas.md) · [Índice](../indice.md) · [FAQ](../faq.md)

Reúne critérios de decisão, estratégia de modelagem e princípio de herança contratual.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Reúne critérios de decisão, estratégia de modelagem e princípio de herança contratual.

## Como trabalhar aqui

1. Identificar conceito e contexto.
2. Ler princípio aplicável.
3. Revisar hierarquia e relações.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Identificar conceito e contexto"] --> B["Ler princípio aplicável"]
 B --> C["Revisar hierarquia e relações"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [contractual-inheritance-principle.md](contractual-inheritance-principle.md) | Explica a herança de contratos de relacionamento na taxonomia. |
| [ontology-decision-criterion.md](ontology-decision-criterion.md) | Perguntas orientadoras para decidir o que pertence à ontologia. |
| [semantic-modelling-strategy.md](semantic-modelling-strategy.md) | Estratégia declarativa documentada; ler junto dos registros posteriores de formalização. |

## Limites e continuidade

Compare a estratégia declarativa com os registros posteriores de formalização de relações; confirme qual interpretação rege a alteração.

[Índice da Wiki](../indice.md) · [Tarefas](../tarefas.md) · [Estado](../estado.md)
