---
name: color-grading
description: Corrigir exposição, contraste e cor com consistência entre cenas.
---

# color-grading

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Inspecione metadados de espaço de cor e fonte. Faça correção antes de look; evite clipping e conversão HDR/SDR implícita. Use FFmpeg eq/curves/colorbalance ou LUT licenciada somente após teste. Compare scopes e frames-chave; preserve tons de pele. Teste no monitor e formato final. Registre filtros, parâmetros e espaço de cor.

## Ferramentas

Filtre o catálogo pelas capacidades: editing, render. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
