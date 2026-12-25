---
name: quality-control
description: Validar vídeo, áudio, transições, legendas e entregáveis com evidências.
---

# quality-control

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Execute ffprobe e teste de decodificação com FFmpeg; confirme dimensões, FPS, duração, presença de streams, ausência de erros. Inspecione início, fim e cada transição; compare legendas e fala e detecte clipping. Verifique referências, mídia e licenças, nomes e pasta final. Use métricas SSIM/VMAF apenas quando houver referência apropriada. Relate aprovado, falhou ou não testado; não confunda metadados com avaliação visual.

## Ferramentas

Filtre o catálogo pelas capacidades: quality, render, captions. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
