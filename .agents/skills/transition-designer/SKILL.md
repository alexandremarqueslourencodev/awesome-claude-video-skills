---
name: transition-designer
description: Criar e validar fade, slide, wipe, zoom e outras transições de vídeo.
---

# transition-designer

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Selecione transições pelo ritmo, não por quantidade. Para quatro cenas com três transições, defina duração de sobreposição menor que ambas as cenas. Com FFmpeg, confirme filtro xfade e normalize fps, timebase, dimensão e formato; offsets acumulados = duração anterior menos sobreposições. Exemplos fade, slideleft e wipeup. Use Remotion/HyperFrames para efeitos personalizados. Valide examples/four-scenes.json com toolkit.py plan; pré-visualize cada junção. Evite flashes rápidos.

## Ferramentas

Filtre o catálogo pelas capacidades: transitions, editing. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
