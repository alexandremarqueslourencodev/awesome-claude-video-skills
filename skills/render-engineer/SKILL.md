---
name: render-engineer
description: Exportar vídeo com parâmetros explícitos e verificar codecs/duração.
---

# render-engineer

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Escolha resolução, FPS, codec, pixel format e áudio segundo plataforma e capacidade. Para MP4 amplo suporte, teste H.264 yuv420p/AAC quando encoder disponível. Use preview antes de render longo e arquivos de saída separados. Faça ffprobe em JSON, compare contêiner, streams, duração e dimensões com plano. Se codec faltar, explique opções, não altere perfil silenciosamente. Registre versão e comando.

## Ferramentas

Filtre o catálogo pelas capacidades: render, editing. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
