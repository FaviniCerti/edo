# EDO × IDO

[Portal](../../README.MD) · [Primeiros passos](../../primeiros-passos.md) · [Conceitos](../../conceitos.md) · [Tarefas](../../tarefas.md) · [Índice](../../indice.md) · [FAQ](../../faq.md)

Apresenta relatório, CSV de curadoria e visualização do alinhamento com IDO/ISO 15926.

[Início](../../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Apresenta relatório, CSV de curadoria e visualização do alinhamento com IDO/ISO 15926.

## Como trabalhar aqui

1. Ler escopo do relatório.
2. Examinar pares no CSV.
3. Revisar módulo IDO.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Ler escopo do relatório"] --> B["Examinar pares no CSV"]
 B --> C["Revisar módulo IDO"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-ido-alignment-curation.csv](edo-ido-alignment-curation.csv) | Tabela de curadoria para filtrar, revisar e registrar correspondências. |
| [edo-ido-alignment-report.md](edo-ido-alignment-report.md) | Relatório legível de alinhamento: critérios, correspondências e observações para revisão. |
| [edo-ido-alignment.html](edo-ido-alignment.html) | Visualização derivada das correspondências de alinhamento. |

## Limites e continuidade

Alinhamento externo não autoriza reparentalizar automaticamente classes do núcleo.

[Índice da Wiki](../../indice.md) · [Tarefas](../../tarefas.md) · [Estado](../../estado.md)
