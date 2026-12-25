---
name: caption-designer
description: Criar legendas SRT/ASS, sincronizar e aplicar estilos de texto.
---

# caption-designer

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Receba segmentos reais com timestamps. Divida em blocos legíveis, preserve sentido e cheque português. Use SRT para interoperabilidade e ASS/libass para estilo; Subtitle Edit/Aegisub opcional. Valide início crescente, fim maior que início, ausência de sobreposição involuntária, duração dentro da mídia. Para burn-in, teste filtro subtitles e fontes; ofereça também arquivo de legenda separado. Revise amostra no tamanho final.

## Ferramentas

Filtre o catálogo pelas capacidades: captions, transcription. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
