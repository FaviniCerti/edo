# Interoperabilidade com IFC

[Portal](../README.MD) · [Primeiros passos](../primeiros-passos.md) · [Conceitos](../conceitos.md) · [Tarefas](../tarefas.md) · [Índice](../indice.md) · [FAQ](../faq.md)

Explica a relação entre semântica de domínio e representação em IFC. O mapeamento concreto fica em mappings/ifc.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Explica a relação entre semântica de domínio e representação em IFC. O mapeamento concreto fica em mappings/ifc.

## Como trabalhar aqui

1. Entender significado de domínio.
2. Consultar interpretação IFC.
3. Conferir mapeamento.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Entender significado de domínio"] --> B["Consultar interpretação IFC"]
 B --> C["Conferir mapeamento"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [interoperability-with-ifc.md](interoperability-with-ifc.md) | Interpretação da relação EDO–IFC e separação entre domínio e esquema. |

## Limites e continuidade

Conceitos da EDO e entidades IFC têm responsabilidades distintas; requisitos do exportador não devem ser inseridos no core por conveniência.

[Índice da Wiki](../indice.md) · [Tarefas](../tarefas.md) · [Estado](../estado.md)
