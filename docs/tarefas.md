# Tarefas e critérios de conclusão

[Portal](README.MD) · [Primeiros passos](primeiros-passos.md) · [Conceitos](conceitos.md) · [Tarefas](tarefas.md) · [Índice](indice.md) · [FAQ](faq.md)

## Propor uma mudança no modelo

1. Fixar domínio, arquivo e commit; localizar entidade, relações e consumidores.
2. Explicar o problema com um exemplo de engenharia.
3. Consultar [critérios semânticos](semantics/README.MD), [templates](development/README.MD) e [decisões](../edo-sandbox/refactor-plan/README.MD).
4. Preparar diff pequeno, impacto e verificações; submeter à revisão técnica.

**Concluído quando:** o problema, a decisão e a evidência estão relacionados à versão alterada. Existência de proposta não significa aceite.

## Comparar JSON com Excel

1. Fixar o par de entrada e saída, revisões das ferramentas e Excel de referência.
2. Conferir schema e estrutura; depois IDs, tipos, unidades, cardinalidade, precisão e nulos conforme contrato acordado.
3. Conferir URI, contexto e regressão do modelo.
4. Guardar diferenças, exceções, resultado e revisão. Evitar tratar igualdade textual como equivalência semântica.

**Concluído quando:** outra pessoa reproduz o resultado e entende cada divergência classificada.

## Investigar branches e versões

1. Identificar heads, ancestralidade e alterações exclusivas.
2. Distinguir experimento, implementação, variante de domínio e referência de entrega.
3. Comparar o efeito das alterações e registrar destino por lote.
4. Resolver conflitos por assunto e revisão; preservar o histórico das entregas.

**Concluído quando:** cada mudança tem destino e evidência. Contagem de commits não comprova integração correta.

## Preparar um pacote de entrega

| Registro | Conteúdo mínimo proposto |
| --- | --- |
| Identidade | Domínio, versão, commit, TTL e responsável |
| Execução | Ferramenta, versão, comando, configuração e ambiente |
| Entradas | Arquivos e hashes, incluindo referência da comparação |
| Saídas | JSON/IFC/derivados pertinentes, diferenças e testes |
| Revisão | Exceções, decisões e aceite aplicável |

A equipe deve confirmar esse contrato para o caso escolhido. As pastas de release não contêm esses pacotes nesta referência.

```mermaid
flowchart TD
 A["Problema e referência"] --> B["Proposta e impacto"]
 B --> C["Execução e evidência"]
 C --> D{"Revisão aceita?"}
 D -->|Sim| E["Registrar entrega"]
 D -->|Não| F["Tratar pendências"]
 F --> B
```
