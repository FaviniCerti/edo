# Perguntas frequentes

[Portal](README.MD) · [Primeiros passos](primeiros-passos.md) · [Conceitos](conceitos.md) · [Tarefas](tarefas.md) · [Índice](indice.md) · [FAQ](faq.md)

## Qual TTL devo abrir?

O [core](../core/README.MD) contém três arquivos. A documentação de refatoração descreve papéis diferentes para eles. Confirme a combinação usada pela ferramenta e pela entrega; não presumir equivalência ou carregar todos indiscriminadamente.

## Onde estão os modelos de rígidos e flexíveis?

A Wiki descreve esta `main`. As variantes de domínio podem estar em outras branches. Nesta árvore, `release/0.1/subsea-flexible-pipes/` contém somente documentação e não há pasta operacional `transitional/edo-srp/`. Confirme a referência de domínio antes de gerar artefatos.

## Posso escolher uma versão pelo nome da branch?

O nome ajuda a localizar, mas não comprova homologação. Registre commit, arquivos, contexto e evidências da entrega.

## O visualizador representa sempre o TTL atual?

Não há essa garantia documental. HTML e JSON são derivados; confira a correspondência entre revisões em [artefatos de consulta](ontology/README.MD).

## Os diretórios release são releases publicadas?

Nesta referência as folhas tinham apenas arquivos de leitura vazios. A Wiki torna esse estado explícito. Um pacote aceito precisa de artefatos e revisão identificados.

## Onde ficaram os READMEs anteriores?

Nas pastas que já tinham README, o conteúdo foi preservado em `README_EDO.MD`. O `README.MD` é a entrada da Wiki visível no diretório.

## A documentação consolida as branches?

Não. Esta publicação organiza a leitura da `main` sem modificar TTLs, taxonomia, mapeamentos ou executar merges de modelos.

## Por que os textos parecem divergir sobre modelagem ou transição?

Há documentos de momentos e escopos diferentes. Use [Estado](estado.md) e os registros de refatoração para identificar a questão e confirmar a decisão com a revisão técnica; a Wiki não resolve divergência semântica por edição silenciosa.

[Preparar uma tarefa](tarefas.md) · [Índice completo](indice.md)
