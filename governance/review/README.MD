# Revisão de mudanças

[Portal](../../docs/README.MD) · [Primeiros passos](../../docs/primeiros-passos.md) · [Conceitos](../../docs/conceitos.md) · [Tarefas](../../docs/tarefas.md) · [Índice](../../docs/indice.md) · [FAQ](../../docs/faq.md)

Contém o vocabulário de threads e comentários e shapes para estruturar registros de revisão.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Contém o vocabulário de threads e comentários e shapes para estruturar registros de revisão.

## Como trabalhar aqui

1. Identificar entidade e proposta.
2. Registrar comentário e evidência.
3. Confirmar resolução.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Identificar entidade e proposta"] --> B["Registrar comentário e evidência"]
 B --> C["Confirmar resolução"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-gov-review-shacl.ttl](edo-gov-review-shacl.ttl) | Shapes dos registros de revisão; selecionar o grafo e o perfil antes de executar. |
| [edo-gov-review.ttl](edo-gov-review.ttl) | Vocabulário de threads, comentários, respostas e resoluções. |

## Limites e continuidade

A resolução de uma discussão não substitui o aceite técnico da mudança ou da entrega.

[Índice da Wiki](../../docs/indice.md) · [Tarefas](../../docs/tarefas.md) · [Estado](../../docs/estado.md)
