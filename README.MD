# Energy Domain Ontology — EDO

**Wiki de modelagem, interoperabilidade e evolução da EDO.**

[Portal](docs/README.MD) · [Primeiros passos](docs/primeiros-passos.md) · [Conceitos](docs/conceitos.md) · [Tarefas](docs/tarefas.md) · [Índice](docs/indice.md) · [FAQ](docs/faq.md)

A EDO organiza conceitos, atributos e relações do domínio de energia. Esta entrada explica como encontrar o modelo, entender decisões e preparar mudanças e entregas reproduzíveis na branch `main`.

## Nesta página

- [Por onde começar](#por-onde-começar)
- [Mapa do repositório](#mapa-do-repositório)
- [Como trabalhar com versões](#como-trabalhar-com-versões)
- [Pastas e arquivos](#pastas-e-arquivos)
- [Estado e continuidade](#estado-e-continuidade)

## Por onde começar

| Preciso de | Caminho |
| --- | --- |
| Conhecer a estrutura e apresentar o projeto | [Portal da Wiki](docs/README.MD) |
| Modelar ou revisar conceitos | [Core](core/README.MD) · [Semântica](docs/semantics/README.MD) |
| Gerar ou conferir representação IFC | [Interoperabilidade](docs/ifc/README.MD) · [EDO–IFC](mappings/ifc/README.MD) |
| Investigar uma decisão ou mudança | [Refatoração](docs/refactoring/README.MD) · [Plano e decisões](edo-sandbox/refactor-plan/README.MD) |
| Consultar alinhamentos externos | [Relatórios e curadoria](docs/alignments/README.MD) · [Módulos](modules/alignments/README.MD) |
| Explorar visualmente | [Visualizador](docs/ontology/viewer/README.MD) |
| Encontrar qualquer pasta | [Índice das 41 pastas](docs/indice.md) |

## Mapa do repositório

```mermaid
flowchart TD
 A["Necessidade de engenharia"] --> B["Core: significado de domínio"]
 A --> C["Sandbox: proposta e impacto"]
 C --> B
 B --> D["Mapeamentos e alinhamentos"]
 B --> E["Governança e revisão"]
 D --> F["Artefatos derivados e entrega"]
 E --> F
 F --> G["Documentação e evidências"]
```

O mapa explica responsabilidades. A presença dos arquivos não comprova uma pipeline implantada ou uma release aceita.

## Como trabalhar com versões

1. Confirme domínio, branch, commit e TTL usados. O nome da branch não certifica a versão de uma entrega.
2. Para onto-poc e onto-tools, registre a versão da ferramenta, os comandos e a configuração reais. Os executáveis não são distribuídos nesta árvore.
3. Preserve TTLs, JSON gerado e Excel de referência. Compare estrutura, identificadores, tipos, unidades e semântica conforme o contrato acordado.
4. Registre diferenças, exceções, verificações e decisão técnica. Consulte [tarefas](docs/tarefas.md) para preparar o pacote reproduzível.

```bash
git clone https://github.com/FaviniCerti/edo.git
cd edo
git switch main
git rev-parse HEAD
```

## Pastas e arquivos

| Pasta | Conteúdo |
| --- | --- |
| [.vscode](.vscode/README.MD) | Guarda preferências locais de edição. É apoio ao ambiente de trabalho, sem substituir validação RDF/OWL. |
| [core](core/README.MD) | Contém três representações Turtle do núcleo: edo.ttl, edo-object-relations.ttl e energy-domain-ontology.ttl. A escolha precisa ser explícita por ferramenta e revisão. |
| [docs](docs/README.MD) | É o portal de leitura do repositório: arquitetura, semântica, interoperabilidade, alinhamentos, desenvolvimento, visualizadores e registros de decisões. |
| [edo-sandbox](edo-sandbox/README.MD) | Isola exploração ontológica e planos de refatoração antes de sua adoção no núcleo. |
| [governance](governance/README.MD) | Separa o registro de revisão das consultas e conceitos de manutenção. Nesta main existem maintenance/ e review/. |
| [mappings](mappings/README.MD) | Separa as regras de representação em esquemas externos da semântica do núcleo. |
| [modules](modules/README.MD) | Organiza alinhamentos externos separados do núcleo. |
| [release](release/README.MD) | Agrupa espaços por versão e domínio. Na árvore verificada, as folhas contêm apenas READMEs vazios. |

| Arquivo | Papel |
| --- | --- |
| [README.MD](README.MD) | Entrada principal da Wiki |
| [README_EDO.MD](README_EDO.MD) | README anterior preservado integralmente |
| [LICENSE.md](LICENSE.md) | Licença CC BY 4.0 e requisitos de atribuição |
| [.editorconfig](.editorconfig) | Convenções de edição |
| [.gitignore](.gitignore) | Arquivos ignorados no versionamento |

## Estado e continuidade

A documentação cobre todas as 41 pastas desta referência da `main`. Cada diretório tem um `README.MD` autoexplicativo com navegação e Mermaid. Os sete READMEs anteriores ficam em `README_EDO.MD`.

O núcleo contém três TTLs com papéis que precisam ser confirmados por consumidor. As folhas de `release/` não têm payload de modelo nesta revisão. Consulte [Estado](docs/estado.md) para as diferenças entre documentação, execução, verificação e aceite.

Esta publicação organiza a Wiki sem alterar modelos nem consolidar outras branches. Para continuar: [Primeiros passos](docs/primeiros-passos.md), [FAQ](docs/faq.md) e [Contribuir](docs/contribuir.md).
