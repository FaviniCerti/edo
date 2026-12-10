# Conceitos para trabalhar com a EDO

[Portal](README.MD) · [Primeiros passos](primeiros-passos.md) · [Conceitos](conceitos.md) · [Tarefas](tarefas.md) · [Índice](indice.md) · [FAQ](faq.md)

| Conceito | Como interpretar no trabalho | Consulte |
| --- | --- | --- |
| Core | Semântica de domínio reutilizável; escolher explicitamente o TTL da revisão | [Núcleo](../core/README.MD) |
| Entidade e atributo | Identidade, definição, hierarquia e informação associada no contexto | [Templates](development/ontology-templates.md) |
| Relação | Vínculo de domínio cuja representação pode variar entre artefatos históricos e formalizados | [Relações](refactoring/object-relations/README.MD) |
| Contexto | Fase, finalidade e condições que dão significado a uma informação | [Semântica](semantics/README.MD) |
| Mapeamento IFC | Interpretação de representação; separado do significado de domínio | [EDO–IFC](../mappings/ifc/README.MD) |
| Alinhamento | Correspondência com outro vocabulário, com tipo e justificativa próprios | [Alinhamentos](../modules/alignments/README.MD) |
| Release | Entrega identificada por referência e evidências; nome de pasta não é aceite | [Entregas](../release/README.MD) |
| Data contract | Obrigações e restrições de uma entrega concreta | [Separação de responsabilidades](refactoring/core-release-data-contract-separation.md) |
| Derivado | HTML, CSV ou JSON produzido a partir de uma referência; precisa de versão compatível | [Artefatos de consulta](ontology/README.MD) |

## Diferenças que exigem revisão

- Um nome semelhante não comprova equivalência semântica.
- Unidade diferente não autoriza conversão automática sem contrato e contexto.
- Uma relação declarativa e uma propriedade OWL formalizada não são intercambiáveis por suposição.
- Os textos de transição e os critérios de modelagem precisam ser interpretados por revisão: há diferenças entre documentos históricos e branches.

```mermaid
flowchart TD
 A["Necessidade de engenharia"] --> B["Conceito e contexto"]
 B --> C["Representação no modelo"]
 C --> D["Mapeamento ou derivação"]
 D --> E["Verificação da entrega"]
```

[Critérios semânticos](semantics/README.MD) · [FAQ](faq.md)
