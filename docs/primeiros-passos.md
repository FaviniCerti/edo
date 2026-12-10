# Primeiros passos

[Portal](README.MD) · [Primeiros passos](primeiros-passos.md) · [Conceitos](conceitos.md) · [Tarefas](tarefas.md) · [Índice](indice.md) · [FAQ](faq.md)

## Escolha sua trilha

| Trabalho | Começar por | Continuar em |
| --- | --- | --- |
| Modelagem | [Core](../core/README.MD) | [Semântica](semantics/README.MD) e [templates](development/ontology-templates.md) |
| IFC | [Interoperabilidade](ifc/README.MD) | [Mapeamento](../mappings/ifc/README.MD) |
| Alinhamento | [Relatórios](alignments/README.MD) | [Módulos](../modules/alignments/README.MD) |
| Investigação de mudança | [Refatoração](refactoring/README.MD) | [Plano e decisões](../edo-sandbox/refactor-plan/README.MD) |
| Consulta visual | [Visualizador](ontology/viewer/README.MD) | [TTL da referência](../core/README.MD) |

## Fixe a referência

```bash
git clone https://github.com/FaviniCerti/edo.git
cd edo
git switch main
git rev-parse HEAD
```

Anote o commit e o arquivo usado. `main`, `edo_develop` e branches de domínio podem conter versões e estruturas diferentes.

## Primeira entrega verificável

1. Escolha um caso de engenharia e confirme domínio e referência técnica.
2. Identifique o TTL e os arquivos auxiliares usados pela ferramenta.
3. Registre versões, comando, parâmetros e ambiente de onto-poc ou onto-tools. Esses executáveis não fazem parte desta árvore.
4. Preserve entradas, JSON e Excel de referência com hashes.
5. Compare estrutura, IDs, tipos, unidades e comportamento esperado; registre exceções e revisão.

```mermaid
flowchart TD
 A["Caso real e referência"] --> B["Entradas fixadas"]
 B --> C["Execução documentada"]
 C --> D["Comparação e revisão"]
 D --> E["Pacote reproduzível"]
```

[Próximo: conceitos](conceitos.md) · [Executar tarefas](tarefas.md)
