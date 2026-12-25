# Instalação segura — CLI primeiro

Não existe instalação universal. Python 3.9+ executa o toolkit, sem dependências pip; confirme Python e Git disponíveis. O teste de mídia requer FFmpeg e ffprobe com xfade, drawtext, subtitles (libass), libx264 e AAC. Leia a documentação oficial: https://ffmpeg.org/download.html e https://ffmpeg.org/ffmpeg-filters.html.

## Passos
1. Execute python3 scripts/toolkit.py doctor (Windows: py scripts/toolkit.py doctor). Verifique SO, arquitetura, disco, RAM/GPU e versões.
2. Escolha ferramenta pelo catálogo. Abra a origem indicada, confira README, LICENSE, release, requisitos, hashes publicados e custos. Não use repositórios arquivados como primeira opção.
3. Proponha comandos concretos, versão e instalação em ambiente isolado. Exemplo de planejamento: Debian/Ubuntu — consulte apt-cache policy ffmpeg; macOS — consulte brew info ffmpeg somente se Homebrew já estiver instalado e suportar seu OS; Windows — consulte winget search ffmpeg somente se winget estiver disponível. Não execute instalação até aprovação. Não instale Homebrew automaticamente em Catalina/Intel antigo.
4. Após autorização, obtenha binários oficiais ou use gerenciador aprovado. Para Python use venv e versões compatíveis; para Node use lockfile da release e npm ci apenas quando o projeto tiver package-lock.json. Não use chaves em comandos ou logs.
5. Rode ffmpeg -version, ffprobe -version, ffmpeg -filters e ffmpeg -encoders. Execute python3 scripts/toolkit.py smoke. Se falhar, diagnostique filtro/encoder/versão; não baixe outro pacote automaticamente.
6. Para ASR, selecione modelo local pequeno e confirme tamanho/licença antes de baixar. Whisper.cpp: siga https://github.com/ggml-org/whisper.cpp; examine --help do binário da versão instalada. Faster-whisper: https://github.com/SYSTRAN/faster-whisper. Não fixe comandos de versões não verificadas.
7. Registre versões, comandos, status, stderr sem segredos, rollback e métricas. Evite alterações globais, sudo sem autorização e scripts remotos sem revisão.

## Perfis
- CPU/Intel antigo: FFmpeg + whisper.cpp modelo pequeno quando compatível; baixa resolução de preview.
- CPU moderna: FFmpeg + faster-whisper CPU, se Python/CTranslate2 suportados.
- GPU: WhisperX, orquestradores e upscale somente após verificar drivers e requisitos.
- Web/React: Remotion ou HyperFrames após checar Node/navegador e condições de licença.

Sem rede, use ferramentas já instaladas ou solicite acesso. Não contorne restrições do host.
