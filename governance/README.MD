# Módulos de governança

[Portal](../docs/README.MD) · [Primeiros passos](../docs/primeiros-passos.md) · [Conceitos](../docs/conceitos.md) · [Tarefas](../docs/tarefas.md) · [Índice](../docs/indice.md) · [FAQ](../docs/faq.md)

Separa o registro de revisão das consultas e conceitos de manutenção. Nesta main existem maintenance/ e review/.

[Início](../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Separa o registro de revisão das consultas e conceitos de manutenção. Nesta main existem maintenance/ e review/.

## Como trabalhar aqui

1. Registrar proposta.
2. Analisar revisão.
3. Executar verificações acordadas.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Registrar proposta"] --> B["Analisar revisão"]
 B --> C["Executar verificações acordadas"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [maintenance](maintenance/README.MD) | Contém a ontologia de manutenção e templates de consulta para apoiar verificações de integridade. |
| [review](review/README.MD) | Contém o vocabulário de threads e comentários e shapes para estruturar registros de revisão. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |


## Limites e continuidade

Esta árvore não contém governance/extraction/. Não inferir presença do módulo de extração a partir de outra branch.

[Índice da Wiki](../docs/indice.md) · [Tarefas](../docs/tarefas.md) · [Estado](../docs/estado.md)
