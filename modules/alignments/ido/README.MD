# Módulo IDO

[Portal](../../../docs/README.MD) · [Primeiros passos](../../../docs/primeiros-passos.md) · [Conceitos](../../../docs/conceitos.md) · [Tarefas](../../../docs/tarefas.md) · [Índice](../../../docs/indice.md) · [FAQ](../../../docs/faq.md)

Contém catálogo, alinhamento EDO–IDO e a referência externa LIS-14.

[Início](../../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Contém catálogo, alinhamento EDO–IDO e a referência externa LIS-14.

## Como trabalhar aqui

1. Resolver referência externa.
2. Examinar alinhamento.
3. Conferir relatório de curadoria.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Resolver referência externa"] --> B["Examinar alinhamento"]
 B --> C["Conferir relatório de curadoria"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [external](external/README.MD) | Preserva LIS-14.ttl como dependência do alinhamento com IDO. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [catalog-v001.xml](catalog-v001.xml) | Catálogo de resolução de referências/imports para ferramentas compatíveis. |
| [edo-ido-alignment.ttl](edo-ido-alignment.ttl) | Declarações formais das correspondências com o vocabulário externo. |

## Limites e continuidade

O alinhamento externo deve permanecer separado da taxonomia do core.

[Índice da Wiki](../../../docs/indice.md) · [Tarefas](../../../docs/tarefas.md) · [Estado](../../../docs/estado.md)
