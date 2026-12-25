---
name: video-editor
description: Montar vídeo com cortes, trim, reenquadramento e organização da timeline.
---

# video-editor

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Inspecione mídia com ffprobe -v error -show_streams -show_format -of json INPUT. Preserve originais. Use FFmpeg para processamento e MoviePy quando Python for necessário; OpenStoryline/OpenMontage são opções após diagnóstico. Normalize resolução, fps, SAR, formato de pixel e áudio antes de concatenar. Use chaveamento por frame ou reencode quando exigir precisão. Exporte timeline editável e rascunho. Verifique duração esperada, cortes e áudio.

## Ferramentas

Filtre o catálogo pelas capacidades: editing, cuts, scene-detection. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
