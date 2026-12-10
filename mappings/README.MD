# Mapeamentos de implementação

[Portal](../docs/README.MD) · [Primeiros passos](../docs/primeiros-passos.md) · [Conceitos](../docs/conceitos.md) · [Tarefas](../docs/tarefas.md) · [Índice](../docs/indice.md) · [FAQ](../docs/faq.md)

Separa as regras de representação em esquemas externos da semântica do núcleo.

[Início](../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Separa as regras de representação em esquemas externos da semântica do núcleo.

## Como trabalhar aqui

1. Identificar destino técnico.
2. Consultar mapeamento.
3. Validar artefato gerado.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Identificar destino técnico"] --> B["Consultar mapeamento"]
 B --> C["Validar artefato gerado"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [ifc](ifc/README.MD) | Contém edo-ifc.ttl, a camada de interpretação e materialização em IFC. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |


## Limites e continuidade

Um mapeamento é uma camada própria; não incorpora automaticamente exigências de esquema ao core.

[Índice da Wiki](../docs/indice.md) · [Tarefas](../docs/tarefas.md) · [Estado](../docs/estado.md)
