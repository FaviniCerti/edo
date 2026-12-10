# Dados do visualizador

[Portal](../../../README.MD) · [Primeiros passos](../../../primeiros-passos.md) · [Conceitos](../../../conceitos.md) · [Tarefas](../../../tarefas.md) · [Índice](../../../indice.md) · [FAQ](../../../faq.md)

Armazena o JSON de exploração consumido pelo visualizador.

[Início](../../../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Armazena o JSON de exploração consumido pelo visualizador.

## Como trabalhar aqui

1. Identificar JSON de entrada.
2. Conferir revisão e conteúdo.
3. Atualizar o derivado com controle.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Identificar JSON de entrada"] --> B["Conferir revisão e conteúdo"]
 B --> C["Atualizar o derivado com controle"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [viewer-explorer-data.json](viewer-explorer-data.json) | Dados estruturados da exploração visual; não presumir identidade com JSON de entrega. |

## Limites e continuidade

O JSON do visualizador não é certificado como o mesmo contrato de JSON gerado por onto-poc ou onto-tools.

[Índice da Wiki](../../../indice.md) · [Tarefas](../../../tarefas.md) · [Estado](../../../estado.md)
