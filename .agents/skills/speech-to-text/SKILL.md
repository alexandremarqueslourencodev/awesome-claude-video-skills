---
name: speech-to-text
description: Transcrever áudio autorizado com timestamps e revisar português.
---

# speech-to-text

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Extraia WAV mono 16 kHz em arquivo separado quando necessário. Prefira whisper.cpp em CPU, faster-whisper quando Python compatível, WhisperX para alinhamento se requisitos permitirem. Confira licença do modelo, idioma pt, tempo e privacidade antes de baixar. Obtenha SRT e JSON com segmentos; nunca invente fala inaudível, sinalize incerteza. Revise names, pontuação, timestamps e sobreposições. Não envie áudio a serviço remoto sem aprovação.

## Ferramentas

Filtre o catálogo pelas capacidades: transcription, alignment. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
