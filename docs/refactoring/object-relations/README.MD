# Refatoração de relações

[Portal](../../README.MD) · [Primeiros passos](../../primeiros-passos.md) · [Conceitos](../../conceitos.md) · [Tarefas](../../tarefas.md) · [Índice](../../indice.md) · [FAQ](../../faq.md)

Preserva o contexto da migração de relações para owl:ObjectProperty e restrições OWL, com snapshots de auditoria.

[Início](../../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Preserva o contexto da migração de relações para owl:ObjectProperty e restrições OWL, com snapshots de auditoria.

## Como trabalhar aqui

1. Entender escopo da migração.
2. Consultar snapshot pertinente.
3. Revalidar no commit atual.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Entender escopo da migração"] --> B["Consultar snapshot pertinente"]
 B --> C["Revalidar no commit atual"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [audit-snapshots](audit-snapshots/README.MD) | Organiza resultados históricos de verificações da refatoração por período. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [README_EDO.MD](README_EDO.MD) | README anterior preservado integralmente; pode conter estrutura ou decisões históricas. |

## Limites e continuidade

Os snapshots são históricos de agosto de 2026, não resultados correntes de validação.

[Consultar README anterior](README_EDO.MD) · [Índice da Wiki](../../indice.md) · [Tarefas](../../tarefas.md) · [Estado](../../estado.md)
