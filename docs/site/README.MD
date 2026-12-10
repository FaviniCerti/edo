# Páginas editoriais

[Portal](../README.MD) · [Primeiros passos](../primeiros-passos.md) · [Conceitos](../conceitos.md) · [Tarefas](../tarefas.md) · [Índice](../indice.md) · [FAQ](../faq.md)

Contém a apresentação conceitual da EDO usada como conteúdo editorial do site.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Contém a apresentação conceitual da EDO usada como conteúdo editorial do site.

## Como trabalhar aqui

1. Ler a apresentação.
2. Navegar para artefatos técnicos.
3. Conferir modelo e revisão.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Ler a apresentação"] --> B["Navegar para artefatos técnicos"]
 B --> C["Conferir modelo e revisão"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [home.md](home.md) | Apresentação editorial do propósito e dos princípios da EDO. |

## Limites e continuidade

Conteúdo editorial explica propósito; não substitui contratos, mapeamentos ou resultados de validação.

[Índice da Wiki](../indice.md) · [Tarefas](../tarefas.md) · [Estado](../estado.md)
