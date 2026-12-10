# Índice da Wiki

[Portal](README.MD) · [Primeiros passos](primeiros-passos.md) · [Conceitos](conceitos.md) · [Tarefas](tarefas.md) · [Índice](indice.md) · [FAQ](faq.md)

## Por assunto

| Assunto | Entrada |
| --- | --- |
| Modelo e conceitos | [Core](../core/README.MD) · [Semântica](semantics/README.MD) |
| Arquitetura e governança | [Arquitetura](architecture/README.MD) · [Governança](../governance/README.MD) |
| IFC e alinhamentos | [Mapeamentos](../mappings/README.MD) · [Alinhamentos](../modules/alignments/README.MD) |
| Mudanças e investigação | [Refatoração](refactoring/README.MD) · [Sandbox](../edo-sandbox/README.MD) |
| Consulta e entrega | [Visualizadores](ontology/README.MD) · [Release](../release/README.MD) |

## Todas as pastas

| Pasta | O que encontrar |
| --- | --- |
| [.vscode](../.vscode/README.MD) | Guarda preferências locais de edição. É apoio ao ambiente de trabalho, sem substituir validação RDF/OWL. |
| [core](../core/README.MD) | Contém três representações Turtle do núcleo: edo.ttl, edo-object-relations.ttl e energy-domain-ontology.ttl. A escolha precisa ser explícita por ferramenta e revisão. |
| [docs](../docs/README.MD) | É o portal de leitura do repositório: arquitetura, semântica, interoperabilidade, alinhamentos, desenvolvimento, visualizadores e registros de decisões. |
| [docs/alignments](../docs/alignments/README.MD) | Reúne relatórios, visualizações e CSVs de curadoria dos alinhamentos EDO–IDO e EDO–CFIHOS. |
| [docs/alignments/cfihos](../docs/alignments/cfihos/README.MD) | Apresenta o relatório, a tabela de curadoria e a visualização HTML do alinhamento com CFIHOS/IOGP. |
| [docs/alignments/ido](../docs/alignments/ido/README.MD) | Apresenta relatório, CSV de curadoria e visualização do alinhamento com IDO/ISO 15926. |
| [docs/architecture](../docs/architecture/README.MD) | Explica a organização do ecossistema e o critério para separar núcleo, governança, mapeamentos e artefatos de entrega. |
| [docs/development](../docs/development/README.MD) | Reúne templates de entidades e atributos e ensaios de diagramas usados no desenvolvimento. |
| [docs/development/tests](../docs/development/tests/README.MD) | Contém um ensaio gráfico genérico e um desenho de planejamento do ecossistema. |
| [docs/governance](../docs/governance/README.MD) | Explica a intenção e o papel da governança ontológica: revisão, evolução controlada e rastreabilidade. |
| [docs/ifc](../docs/ifc/README.MD) | Explica a relação entre semântica de domínio e representação em IFC. O mapeamento concreto fica em mappings/ifc. |
| [docs/ontology](../docs/ontology/README.MD) | Contém uma renderização HTML da ontologia e os recursos do visualizador. |
| [docs/ontology/viewer](../docs/ontology/viewer/README.MD) | Reúne páginas HTML de entrada, arquitetura e exploração, com dados auxiliares em data/. |
| [docs/ontology/viewer/data](../docs/ontology/viewer/data/README.MD) | Armazena o JSON de exploração consumido pelo visualizador. |
| [docs/refactoring](../docs/refactoring/README.MD) | Reúne fronteiras entre core, releases, data contracts e CDE, inventário de atributos de ciclo de vida e registro de fechamento. |
| [docs/refactoring/object-relations](../docs/refactoring/object-relations/README.MD) | Preserva o contexto da migração de relações para owl:ObjectProperty e restrições OWL, com snapshots de auditoria. |
| [docs/refactoring/object-relations/audit-snapshots](../docs/refactoring/object-relations/audit-snapshots/README.MD) | Organiza resultados históricos de verificações da refatoração por período. |
| [docs/refactoring/object-relations/audit-snapshots/2026-08](../docs/refactoring/object-relations/audit-snapshots/2026-08/README.MD) | Reúne relatórios TXT sobre relações estruturais, processos, conexões e interfaces elétricas e ópticas. |
| [docs/semantics](../docs/semantics/README.MD) | Reúne critérios de decisão, estratégia de modelagem e princípio de herança contratual. |
| [docs/site](../docs/site/README.MD) | Contém a apresentação conceitual da EDO usada como conteúdo editorial do site. |
| [docs/transitional](../docs/transitional/README.MD) | Contém o texto conceitual de transição desta main. A pasta é documental, sem ontologia de domínio distribuída aqui. |
| [edo-sandbox](../edo-sandbox/README.MD) | Isola exploração ontológica e planos de refatoração antes de sua adoção no núcleo. |
| [edo-sandbox/refactor-plan](../edo-sandbox/refactor-plan/README.MD) | Reúne plano de implantação, decisões tomadas, decisões pendentes, manifesto e patches. |
| [edo-sandbox/refactor-plan/git-patches-01](../edo-sandbox/refactor-plan/git-patches-01/README.MD) | Preserva um patch Git da taxonomia de anotações para inspeção em conjunto com o manifesto. |
| [governance](../governance/README.MD) | Separa o registro de revisão das consultas e conceitos de manutenção. Nesta main existem maintenance/ e review/. |
| [governance/maintenance](../governance/maintenance/README.MD) | Contém a ontologia de manutenção e templates de consulta para apoiar verificações de integridade. |
| [governance/review](../governance/review/README.MD) | Contém o vocabulário de threads e comentários e shapes para estruturar registros de revisão. |
| [mappings](../mappings/README.MD) | Separa as regras de representação em esquemas externos da semântica do núcleo. |
| [mappings/ifc](../mappings/ifc/README.MD) | Contém edo-ifc.ttl, a camada de interpretação e materialização em IFC. |
| [modules](../modules/README.MD) | Organiza alinhamentos externos separados do núcleo. |
| [modules/alignments](../modules/alignments/README.MD) | Reúne o módulo agregador, catálogos e alinhamentos com CFIHOS e IDO. |
| [modules/alignments/cfihos](../modules/alignments/cfihos/README.MD) | Contém catálogo e Turtle com correspondências EDO–CFIHOS. |
| [modules/alignments/ido](../modules/alignments/ido/README.MD) | Contém catálogo, alinhamento EDO–IDO e a referência externa LIS-14. |
| [modules/alignments/ido/external](../modules/alignments/ido/external/README.MD) | Preserva LIS-14.ttl como dependência do alinhamento com IDO. |
| [release](../release/README.MD) | Agrupa espaços por versão e domínio. Na árvore verificada, as folhas contêm apenas READMEs vazios. |
| [release/0.1](../release/0.1/README.MD) | Organiza core e subsea-flexible-pipes. Não há payload de ontologia nessas folhas nesta referência. |
| [release/0.1/core](../release/0.1/core/README.MD) | Espaço reservado para uma entrega do core; o arquivo anterior estava vazio. |
| [release/0.1/subsea-flexible-pipes](../release/0.1/subsea-flexible-pipes/README.MD) | Espaço reservado para entrega de dutos flexíveis; o arquivo anterior estava vazio. |
| [release/0.2](../release/0.2/README.MD) | Organiza core e electric-hydraulic-umbilicals, com folhas documentais sem payload de modelo. |
| [release/0.2/core](../release/0.2/core/README.MD) | Espaço reservado para uma entrega do core; o arquivo anterior estava vazio. |
| [release/0.2/electric-hydraulic-umbilicals](../release/0.2/electric-hydraulic-umbilicals/README.MD) | Espaço reservado para entrega de umbilicais elétrico-hidráulicos; o arquivo anterior estava vazio. |
