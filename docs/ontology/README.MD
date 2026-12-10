# Artefatos de consulta da ontologia

[Portal](../README.MD) · [Primeiros passos](../primeiros-passos.md) · [Conceitos](../conceitos.md) · [Tarefas](../tarefas.md) · [Índice](../indice.md) · [FAQ](../faq.md)

Contém uma renderização HTML da ontologia e os recursos do visualizador.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Contém uma renderização HTML da ontologia e os recursos do visualizador.

## Como trabalhar aqui

1. Abrir a visualização.
2. Localizar entidade.
3. Conferir definição no TTL.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Abrir a visualização"] --> B["Localizar entidade"]
 B --> C["Conferir definição no TTL"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [viewer](viewer/README.MD) | Reúne páginas HTML de entrada, arquitetura e exploração, com dados auxiliares em data/. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [energy-domain-ontology.html](energy-domain-ontology.html) | Renderização HTML da ontologia, para consulta humana e sem substituir o TTL. |

## Limites e continuidade

HTML é representação derivada e pode estar em revisão diferente do TTL que você pretende usar.

[Índice da Wiki](../indice.md) · [Tarefas](../tarefas.md) · [Estado](../estado.md)
