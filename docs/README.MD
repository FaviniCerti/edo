# Wiki EDO

[Portal](README.MD) · [Primeiros passos](primeiros-passos.md) · [Conceitos](conceitos.md) · [Tarefas](tarefas.md) · [Índice](indice.md) · [FAQ](faq.md)

É o portal de leitura do repositório: arquitetura, semântica, interoperabilidade, alinhamentos, desenvolvimento, visualizadores e registros de decisões.

[Início](../README.MD) · [Pasta acima](../README.MD)

## Nesta página

- [Papel e uso](#papel-e-uso)
- [Como trabalhar aqui](#como-trabalhar-aqui)
- [Fluxo de trabalho](#fluxo-de-trabalho)
- [Conteúdo da pasta](#conteúdo-da-pasta)
- [Limites e continuidade](#limites-e-continuidade)

## Papel e uso

É o portal de leitura do repositório: arquitetura, semântica, interoperabilidade, alinhamentos, desenvolvimento, visualizadores e registros de decisões.

## Como trabalhar aqui

1. Escolher uma trilha.
2. Ler regra e exemplo.
3. Aplicar com evidência.
4. Registre o arquivo e o commit usados, o resultado observado e o próximo passo quando houver execução ou proposta.

## Fluxo de trabalho

O diagrama orienta a leitura e a preparação da atividade; não declara uma automação implantada.

```mermaid
flowchart TD
 A["Escolher uma trilha"] --> B["Ler regra e exemplo"]
 B --> C["Aplicar com evidência"]
 C --> D{"Contexto e evidência suficientes?"}
 D -->|Sim| E["Registrar resultado e revisão"]
 D -->|Não| F["Explicitar pendência"]
```

## Conteúdo da pasta

### Trilhas da Wiki

| Preciso de | Abrir |
| --- | --- |
| Começar ou apresentar a EDO | [Primeiros passos](primeiros-passos.md) |
| Entender os termos | [Conceitos](conceitos.md) |
| Preparar execução ou mudança | [Tarefas](tarefas.md) |
| Encontrar qualquer pasta | [Índice completo](indice.md) |
| Resolver uma dúvida | [FAQ](faq.md) |
| Contribuir | [Revisão e contribuição](contribuir.md) |
| Distinguir documentado de aceito | [Estado e referências](estado.md) |

### Subpastas

| Pasta | O que encontrar |
| --- | --- |
| [alignments](alignments/README.MD) | Reúne relatórios, visualizações e CSVs de curadoria dos alinhamentos EDO–IDO e EDO–CFIHOS. |
| [architecture](architecture/README.MD) | Explica a organização do ecossistema e o critério para separar núcleo, governança, mapeamentos e artefatos de entrega. |
| [development](development/README.MD) | Reúne templates de entidades e atributos e ensaios de diagramas usados no desenvolvimento. |
| [governance](governance/README.MD) | Explica a intenção e o papel da governança ontológica: revisão, evolução controlada e rastreabilidade. |
| [ifc](ifc/README.MD) | Explica a relação entre semântica de domínio e representação em IFC. O mapeamento concreto fica em mappings/ifc. |
| [ontology](ontology/README.MD) | Contém uma renderização HTML da ontologia e os recursos do visualizador. |
| [refactoring](refactoring/README.MD) | Reúne fronteiras entre core, releases, data contracts e CDE, inventário de atributos de ciclo de vida e registro de fechamento. |
| [semantics](semantics/README.MD) | Reúne critérios de decisão, estratégia de modelagem e princípio de herança contratual. |
| [site](site/README.MD) | Contém a apresentação conceitual da EDO usada como conteúdo editorial do site. |
| [transitional](transitional/README.MD) | Contém o texto conceitual de transição desta main. A pasta é documental, sem ontologia de domínio distribuída aqui. |

### Arquivos

| Arquivo | O que faz |
| --- | --- |
| [README.MD](README.MD) | Entrada da Wiki: propósito, procedimento, diagrama, arquivos e continuidade. |
| [EntitiesClasifications.md](EntitiesClasifications.md) | Arquivo vazio nesta revisão; não contém uma classificação documentada. |
| [README_EDO.MD](README_EDO.MD) | README anterior preservado integralmente; pode conter estrutura ou decisões históricas. |
| [edo-logo.png](edo-logo.png) | Imagem de identidade visual da documentação. |
| [edo-logo2.png](edo-logo2.png) | Imagem de identidade visual da documentação. |
| [energy-domain-ontology.html](energy-domain-ontology.html) | Renderização HTML também presente na raiz documental; confirmar revisão antes de reutilizar. |
| [index.md](index.md) | Entrada do site; alguns links .html são destinados à geração do website, não à navegação da Wiki no GitHub. |
| [taxonomy.json](taxonomy.json) | Taxonomia em JSON para consulta; confirmar correspondência com o TTL escolhido. |

## Limites e continuidade

Os READMEs explicam o conteúdo; os arquivos de modelagem continuam sendo a referência técnica do comportamento.

[Consultar README anterior](README_EDO.MD) · [Índice da Wiki](indice.md) · [Tarefas](tarefas.md) · [Estado](estado.md)
