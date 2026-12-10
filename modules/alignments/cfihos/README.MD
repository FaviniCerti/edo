# Módulo CFIHOS

[Portal](../../../docs/README.MD) · [Primeiros passos](../../../docs/primeiros-passos.md) · [Conceitos](../../../docs/conceitos.md) · [Tarefas](../../../docs/tarefas.md) · [Índice](../../../docs/indice.md) · [FAQ](../../../docs/faq.md)

Contém catálogo e Turtle com correspondências EDO–CFIHOS.

[Início](../../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Contém catálogo e Turtle com correspondências EDO–CFIHOS.

## Como trabalhar aqui

1. Conferir catálogo.
2. Ler correspondência e tipo.
3. Revisar relatório e CSV.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Conferir catálogo"] --> B["Ler correspondência e tipo"]
 B --> C["Revisar relatório e CSV"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [catalog-v001.xml](catalog-v001.xml) | Catálogo de resolução de referências/imports para ferramentas compatíveis. |
| [edo-cfihos-alignment.ttl](edo-cfihos-alignment.ttl) | Declarações formais das correspondências com o vocabulário externo. |

## Limites e continuidade

Não converter correspondências de aproximação em equivalências sem revisão semântica.

[Índice da Wiki](../../../docs/indice.md) · [Tarefas](../../../docs/tarefas.md) · [Estado](../../../docs/estado.md)
