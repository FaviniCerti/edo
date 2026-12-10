# Manutenção e qualidade

[Portal](../../docs/README.MD) · [Primeiros passos](../../docs/primeiros-passos.md) · [Conceitos](../../docs/conceitos.md) · [Tarefas](../../docs/tarefas.md) · [Índice](../../docs/indice.md) · [FAQ](../../docs/faq.md)

Contém a ontologia de manutenção e templates de consulta para apoiar verificações de integridade.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Contém a ontologia de manutenção e templates de consulta para apoiar verificações de integridade.

## Como trabalhar aqui

1. Selecionar grafo.
2. Executar consulta pertinente.
3. Registrar resultado e revisão.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Selecionar grafo"] --> B["Executar consulta pertinente"]
 B --> C["Registrar resultado e revisão"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-gov-maintenance.ttl](edo-gov-maintenance.ttl) | Vocabulário de manutenção e templates SPARQL para verificações. |

## Limites e continuidade

O arquivo Turtle não substitui o executor de consultas nem comprova que as verificações foram executadas.

[Índice da Wiki](../../docs/indice.md) · [Tarefas](../../docs/tarefas.md) · [Estado](../../docs/estado.md)
