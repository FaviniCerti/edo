# Plano e decisões de refatoração

[Portal](../../docs/README.MD) · [Primeiros passos](../../docs/primeiros-passos.md) · [Conceitos](../../docs/conceitos.md) · [Tarefas](../../docs/tarefas.md) · [Índice](../../docs/indice.md) · [FAQ](../../docs/faq.md)

Reúne plano de implantação, decisões tomadas, decisões pendentes, manifesto e patches.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Reúne plano de implantação, decisões tomadas, decisões pendentes, manifesto e patches.

## Como trabalhar aqui

1. Ler plano e manifesto.
2. Distinguir decisão de pendência.
3. Conferir patch e evidência.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Ler plano e manifesto"] --> B["Distinguir decisão de pendência"]
 B --> C["Conferir patch e evidência"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [git-patches-01](git-patches-01/README.MD) | Preserva um patch Git da taxonomia de anotações para inspeção em conjunto com o manifesto. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-refactor-decisions-to-be-taken.md](edo-refactor-decisions-to-be-taken.md) | Decisões pendentes com contexto e opções a confirmar. |
| [edo-refactor-decisions.md](edo-refactor-decisions.md) | Registro das decisões tomadas para o plano de refatoração. |
| [refactor-patches-manifest.md](refactor-patches-manifest.md) | Relação de patches, escopo e condições de aplicação. |
| [refactor.md](refactor.md) | Plano de implantação da refatoração e separação de camadas. |

## Limites e continuidade

Os estados precisam ser lidos no contexto do documento e da revisão; não executar todos os patches por existirem na pasta.

[Índice da Wiki](../../docs/indice.md) · [Tarefas](../../docs/tarefas.md) · [Estado](../../docs/estado.md)
