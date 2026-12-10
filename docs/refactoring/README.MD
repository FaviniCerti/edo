# Registros de refatoração

[Portal](../README.MD) · [Primeiros passos](../primeiros-passos.md) · [Conceitos](../conceitos.md) · [Tarefas](../tarefas.md) · [Índice](../indice.md) · [FAQ](../faq.md)

Reúne fronteiras entre core, releases, data contracts e CDE, inventário de atributos de ciclo de vida e registro de fechamento.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Reúne fronteiras entre core, releases, data contracts e CDE, inventário de atributos de ciclo de vida e registro de fechamento.

## Como trabalhar aqui

1. Ler fronteira e decisão.
2. Conferir impacto no modelo.
3. Relacionar evidência histórica.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Ler fronteira e decisão"] --> B["Conferir impacto no modelo"]
 B --> C["Relacionar evidência histórica"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [object-relations](object-relations/README.MD) | Preserva o contexto da migração de relações para owl:ObjectProperty e restrições OWL, com snapshots de auditoria. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [core-release-data-contract-separation.md](core-release-data-contract-separation.md) | Critérios para separar semântica reutilizável, domínio e obrigação de entrega. |
| [lifecycle-attributes-inventory.md](lifecycle-attributes-inventory.md) | Inventário e contexto de atributos dependentes do ciclo de vida. |
| [navigation-cde-boundary.md](navigation-cde-boundary.md) | Fronteira entre core, EDO–IFC, navegação, CDE e visualização. |
| [refactoring-closure.md](refactoring-closure.md) | Registro do ciclo de refatoração e suas mudanças declaradas. |

## Limites e continuidade

Documento de fechamento registra um ciclo específico; não homologa toda branch ou alteração posterior.

[Índice da Wiki](../indice.md) · [Tarefas](../tarefas.md) · [Estado](../estado.md)
