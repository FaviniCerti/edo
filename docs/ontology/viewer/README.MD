# Visualizador EDO

[Portal](../../README.MD) · [Primeiros passos](../../primeiros-passos.md) · [Conceitos](../../conceitos.md) · [Tarefas](../../tarefas.md) · [Índice](../../indice.md) · [FAQ](../../faq.md)

Reúne páginas HTML de entrada, arquitetura e exploração, com dados auxiliares em data/.

[Início](../../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Reúne páginas HTML de entrada, arquitetura e exploração, com dados auxiliares em data/.

## Como trabalhar aqui

1. Escolher uma visualização.
2. Consultar dados apresentados.
3. Confirmar revisão do modelo.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Escolher uma visualização"] --> B["Consultar dados apresentados"]
 B --> C["Confirmar revisão do modelo"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [data](data/README.MD) | Armazena o JSON de exploração consumido pelo visualizador. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [architecture.html](architecture.html) | Página do visualizador voltada à arquitetura do modelo. |
| [explorer.html](explorer.html) | Página de exploração do modelo com dados auxiliares. |
| [index.html](index.html) | Entrada HTML do visualizador. |

## Limites e continuidade

A existência das páginas não comprova que o serviço esteja publicado, atualizado ou integrado às ferramentas da equipe.

[Índice da Wiki](../../indice.md) · [Tarefas](../../tarefas.md) · [Estado](../../estado.md)
