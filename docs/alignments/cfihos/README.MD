# EDO × CFIHOS

[Portal](../../README.MD) · [Primeiros passos](../../primeiros-passos.md) · [Conceitos](../../conceitos.md) · [Tarefas](../../tarefas.md) · [Índice](../../indice.md) · [FAQ](../../faq.md)

Apresenta o relatório, a tabela de curadoria e a visualização HTML do alinhamento com CFIHOS/IOGP.

[Início](../../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Apresenta o relatório, a tabela de curadoria e a visualização HTML do alinhamento com CFIHOS/IOGP.

## Como trabalhar aqui

1. Ler critérios do relatório.
2. Examinar pares no CSV.
3. Revisar módulo CFIHOS.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Ler critérios do relatório"] --> B["Examinar pares no CSV"]
 B --> C["Revisar módulo CFIHOS"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-cfihos-alignment-curation.csv](edo-cfihos-alignment-curation.csv) | Tabela de curadoria para filtrar, revisar e registrar correspondências. |
| [edo-cfihos-alignment-report.md](edo-cfihos-alignment-report.md) | Relatório legível de alinhamento: critérios, correspondências e observações para revisão. |
| [edo-cfihos-alignment.html](edo-cfihos-alignment.html) | Visualização derivada das correspondências de alinhamento. |

## Limites e continuidade

Correspondência registrada não deve ser interpretada como equivalência universal; preserve tipo e justificativa de cada mapeamento.

[Índice da Wiki](../../indice.md) · [Tarefas](../../tarefas.md) · [Estado](../../estado.md)
