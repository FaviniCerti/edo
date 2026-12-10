# Espaço da versão 0.1

[Portal](../../docs/README.MD) · [Primeiros passos](../../docs/primeiros-passos.md) · [Conceitos](../../docs/conceitos.md) · [Tarefas](../../docs/tarefas.md) · [Índice](../../docs/indice.md) · [FAQ](../../docs/faq.md)

Organiza core e subsea-flexible-pipes. Não há payload de ontologia nessas folhas nesta referência.

[Início](../../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Organiza core e subsea-flexible-pipes. Não há payload de ontologia nessas folhas nesta referência.

## Como trabalhar aqui

1. Escolher domínio.
2. Preparar pacote verificável.
3. Registrar aceite.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Escolher domínio"] --> B["Preparar pacote verificável"]
 B --> C["Registrar aceite"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [core](core/README.MD) | Espaço reservado para uma entrega do core; o arquivo anterior estava vazio. |
| [subsea-flexible-pipes](subsea-flexible-pipes/README.MD) | Espaço reservado para entrega de dutos flexíveis; o arquivo anterior estava vazio. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |


## Limites e continuidade

Diretório reservado não é certificado de uma versão entregue.

[Índice da Wiki](../../docs/indice.md) · [Tarefas](../../docs/tarefas.md) · [Estado](../../docs/estado.md)
