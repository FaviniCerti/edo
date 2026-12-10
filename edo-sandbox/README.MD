# Sandbox de modelagem

[Portal](../docs/README.MD) · [Primeiros passos](../docs/primeiros-passos.md) · [Conceitos](../docs/conceitos.md) · [Tarefas](../docs/tarefas.md) · [Índice](../docs/indice.md) · [FAQ](../docs/faq.md)

Isola exploração ontológica e planos de refatoração antes de sua adoção no núcleo.

[Início](../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Isola exploração ontológica e planos de refatoração antes de sua adoção no núcleo.

## Como trabalhar aqui

1. Formular hipótese.
2. Analisar impacto no sandbox.
3. Encaminhar proposta revisável.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Formular hipótese"] --> B["Analisar impacto no sandbox"]
 B --> C["Encaminhar proposta revisável"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [refactor-plan](refactor-plan/README.MD) | Reúne plano de implantação, decisões tomadas, decisões pendentes, manifesto e patches. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-annotation-taxonomy.ttl](edo-annotation-taxonomy.ttl) | Taxonomia experimental de anotações. |
| [edo-sandbox.ttl](edo-sandbox.ttl) | Modelo experimental isolado do núcleo. |

## Limites e continuidade

Experimento ou plano existente não implica autorização de aplicar a mudança no núcleo.

[Índice da Wiki](../docs/indice.md) · [Tarefas](../docs/tarefas.md) · [Estado](../docs/estado.md)
