# Arquitetura da EDO

[Portal](../README.MD) · [Primeiros passos](../primeiros-passos.md) · [Conceitos](../conceitos.md) · [Tarefas](../tarefas.md) · [Índice](../indice.md) · [FAQ](../faq.md)

Explica a organização do ecossistema e o critério para separar núcleo, governança, mapeamentos e artefatos de entrega.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Explica a organização do ecossistema e o critério para separar núcleo, governança, mapeamentos e artefatos de entrega.

## Como trabalhar aqui

1. Identificar responsabilidade.
2. Consultar critério arquitetural.
3. Posicionar a proposta.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Identificar responsabilidade"] --> B["Consultar critério arquitetural"]
 B --> C["Posicionar a proposta"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [architecture-of-the-edo.md](architecture-of-the-edo.md) | Organização do ecossistema e papéis das partes. |
| [ecosystem-decision-criterion.md](ecosystem-decision-criterion.md) | Critério arquitetural de separação de responsabilidades. |

## Limites e continuidade

Há descrições históricas de transição com escopos diferentes entre branches. A definição de uso deve ser confirmada para a revisão escolhida.

[Índice da Wiki](../indice.md) · [Tarefas](../tarefas.md) · [Estado](../estado.md)
