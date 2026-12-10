# Mapeamento EDO–IFC

[Portal](../../docs/README.MD) · [Primeiros passos](../../docs/primeiros-passos.md) · [Conceitos](../../docs/conceitos.md) · [Tarefas](../../docs/tarefas.md) · [Índice](../../docs/indice.md) · [FAQ](../../docs/faq.md)

Contém edo-ifc.ttl, a camada de interpretação e materialização em IFC.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Contém edo-ifc.ttl, a camada de interpretação e materialização em IFC.

## Como trabalhar aqui

1. Selecionar conceito EDO.
2. Examinar regra EDO–IFC.
3. Conferir materialização.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Selecionar conceito EDO"] --> B["Examinar regra EDO–IFC"]
 B --> C["Conferir materialização"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-ifc.ttl](edo-ifc.ttl) | Mapeamento e materialização de conceitos e relações da EDO em IFC. |

## Limites e continuidade

A geração real exige ferramenta, configuração e caso de entrada identificados; este diretório não contém o executável gerador.

[Índice da Wiki](../../docs/indice.md) · [Tarefas](../../docs/tarefas.md) · [Estado](../../docs/estado.md)
