# Módulos complementares

[Portal](../docs/README.MD) · [Primeiros passos](../docs/primeiros-passos.md) · [Conceitos](../docs/conceitos.md) · [Tarefas](../docs/tarefas.md) · [Índice](../docs/indice.md) · [FAQ](../docs/faq.md)

Organiza alinhamentos externos separados do núcleo.

[Início](../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Organiza alinhamentos externos separados do núcleo.

## Como trabalhar aqui

1. Escolher módulo.
2. Conferir imports e catálogo.
3. Revisar correspondências.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Escolher módulo"] --> B["Conferir imports e catálogo"]
 B --> C["Revisar correspondências"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [alignments](alignments/README.MD) | Reúne o módulo agregador, catálogos e alinhamentos com CFIHOS e IDO. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |


## Limites e continuidade

Carregar um módulo é diferente de aceitar todas as suas correspondências para uma entrega.

[Índice da Wiki](../docs/indice.md) · [Tarefas](../docs/tarefas.md) · [Estado](../docs/estado.md)
