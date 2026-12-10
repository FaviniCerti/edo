# Patches de refatoração

[Portal](../../../docs/README.MD) · [Primeiros passos](../../../docs/primeiros-passos.md) · [Conceitos](../../../docs/conceitos.md) · [Tarefas](../../../docs/tarefas.md) · [Índice](../../../docs/indice.md) · [FAQ](../../../docs/faq.md)

Preserva um patch Git da taxonomia de anotações para inspeção em conjunto com o manifesto.

[Início](../../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Preserva um patch Git da taxonomia de anotações para inspeção em conjunto com o manifesto.

## Como trabalhar aqui

1. Ler manifesto.
2. Examinar diff do patch.
3. Validar aplicação no contexto.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Ler manifesto"] --> B["Examinar diff do patch"]
 B --> C["Validar aplicação no contexto"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [0001-annotation-taxonomy.patch](0001-annotation-taxonomy.patch) | Diff Git para inspeção da taxonomia de anotações; não é execução automática. |

## Limites e continuidade

Não aplicar automaticamente: o patch pode depender de uma base histórica e do aceite da alteração.

[Índice da Wiki](../../../docs/indice.md) · [Tarefas](../../../docs/tarefas.md) · [Estado](../../../docs/estado.md)
