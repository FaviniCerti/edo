# Documentação dos alinhamentos

[Portal](../README.MD) · [Primeiros passos](../primeiros-passos.md) · [Conceitos](../conceitos.md) · [Tarefas](../tarefas.md) · [Índice](../indice.md) · [FAQ](../faq.md)

Reúne relatórios, visualizações e CSVs de curadoria dos alinhamentos EDO–IDO e EDO–CFIHOS.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Reúne relatórios, visualizações e CSVs de curadoria dos alinhamentos EDO–IDO e EDO–CFIHOS.

## Como trabalhar aqui

1. Consultar relatório.
2. Revisar correspondências no CSV.
3. Conferir o módulo Turtle.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Consultar relatório"] --> B["Revisar correspondências no CSV"]
 B --> C["Conferir o módulo Turtle"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [cfihos](cfihos/README.MD) | Apresenta o relatório, a tabela de curadoria e a visualização HTML do alinhamento com CFIHOS/IOGP. |
| [ido](ido/README.MD) | Apresenta relatório, CSV de curadoria e visualização do alinhamento com IDO/ISO 15926. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-alignment-overview.html](edo-alignment-overview.html) | Visualização derivada das correspondências de alinhamento. |
| [overview.md](overview.md) | Visão geral dos relatórios e da curadoria de alinhamentos. |

## Limites e continuidade

Os relatórios são derivados; a mudança no alinhamento deve partir do módulo e ser refletida nos derivados.

[Índice da Wiki](../indice.md) · [Tarefas](../tarefas.md) · [Estado](../estado.md)
