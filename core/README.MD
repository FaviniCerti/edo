# Núcleo semântico

[Portal](../docs/README.MD) · [Primeiros passos](../docs/primeiros-passos.md) · [Conceitos](../docs/conceitos.md) · [Tarefas](../docs/tarefas.md) · [Índice](../docs/indice.md) · [FAQ](../docs/faq.md)

Contém três representações Turtle do núcleo: edo.ttl, edo-object-relations.ttl e energy-domain-ontology.ttl. A escolha precisa ser explícita por ferramenta e revisão.

[Início](../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

Contém três representações Turtle do núcleo: edo.ttl, edo-object-relations.ttl e energy-domain-ontology.ttl. A escolha precisa ser explícita por ferramenta e revisão.

## Como trabalhar aqui

1. Selecionar TTL e commit.
2. Analisar conceitos e relações.
3. Verificar e revisar mudança.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Selecionar TTL e commit"] --> B["Analisar conceitos e relações"]
 B --> C["Verificar e revisar mudança"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [edo-object-relations.ttl](edo-object-relations.ttl) | Representação com relações de domínio formalizadas como propriedades de objeto e restrições OWL, conforme o registro de refatoração. |
| [edo.ttl](edo.ttl) | Modelo de referência citado nos documentos de refatoração e inventários de atributos; confirmar a revisão usada pelo consumidor. |
| [energy-domain-ontology.ttl](energy-domain-ontology.ttl) | Representação existente do núcleo; confirmar relação com os demais TTLs antes de escolher entrada da ferramenta. |

## Limites e continuidade

A documentação de refatoração descreve a formalização de relações em edo-object-relations.ttl sem substituir automaticamente edo.ttl. Não carregar todos os arquivos como equivalentes por inferência.

[Índice da Wiki](../docs/indice.md) · [Tarefas](../docs/tarefas.md) · [Estado](../docs/estado.md)
