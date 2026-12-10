# Alinhamentos externos

[Portal](../../docs/README.MD) · [Primeiros passos](../../docs/primeiros-passos.md) · [Conceitos](../../docs/conceitos.md) · [Tarefas](../../docs/tarefas.md) · [Índice](../../docs/indice.md) · [FAQ](../../docs/faq.md)

Reúne o módulo agregador, catálogos e alinhamentos com CFIHOS e IDO.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Reúne o módulo agregador, catálogos e alinhamentos com CFIHOS e IDO.

## Como trabalhar aqui

1. Ler módulo agregador.
2. Resolver imports pelo catálogo.
3. Examinar alinhamento específico.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Ler módulo agregador"] --> B["Resolver imports pelo catálogo"]
 B --> C["Examinar alinhamento específico"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [cfihos](cfihos/README.MD) | Contém catálogo e Turtle com correspondências EDO–CFIHOS. |
| [ido](ido/README.MD) | Contém catálogo, alinhamento EDO–IDO e a referência externa LIS-14. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [catalog-v001.xml](catalog-v001.xml) | Catálogo de resolução de referências/imports para ferramentas compatíveis. |
| [edo-alignment.ttl](edo-alignment.ttl) | Módulo agregador dos alinhamentos externos. |

## Limites e continuidade

Os relatórios legíveis ficam em docs/alignments; os TTLs desta pasta guardam as declarações formais.

[Índice da Wiki](../../docs/indice.md) · [Tarefas](../../docs/tarefas.md) · [Estado](../../docs/estado.md)
