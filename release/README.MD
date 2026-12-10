# Organização de entregas

[Portal](../docs/README.MD) · [Primeiros passos](../docs/primeiros-passos.md) · [Conceitos](../docs/conceitos.md) · [Tarefas](../docs/tarefas.md) · [Índice](../docs/indice.md) · [FAQ](../docs/faq.md)

Agrupa espaços por versão e domínio. Na árvore verificada, as folhas contêm apenas READMEs vazios.

[Início](../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Agrupa espaços por versão e domínio. Na árvore verificada, as folhas contêm apenas READMEs vazios.

## Como trabalhar aqui

1. Fixar referência candidata.
2. Preparar artefatos e manifesto.
3. Revisar e aceitar entrega.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Fixar referência candidata"] --> B["Preparar artefatos e manifesto"]
 B --> C["Revisar e aceitar entrega"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [0.1](0.1/README.MD) | Organiza core e subsea-flexible-pipes. Não há payload de ontologia nessas folhas nesta referência. |
| [0.2](0.2/README.MD) | Organiza core e electric-hydraulic-umbilicals, com folhas documentais sem payload de modelo. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |


## Limites e continuidade

A presença de diretórios 0.1 e 0.2 não comprova serializações publicadas ou releases homologadas.

[Índice da Wiki](../docs/indice.md) · [Tarefas](../docs/tarefas.md) · [Estado](../docs/estado.md)
