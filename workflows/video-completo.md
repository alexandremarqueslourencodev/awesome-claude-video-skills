# Vídeo completo — workflow de execução

1. Diagnóstico: environment-doctor e tool-installer. Execute doctor e validate. Escolha engine com recursos existentes.
2. Briefing: video-director, script-writer e storyboard-designer. Registre entradas, proporção, roteiro, duração e assets autorizados.
3. Timeline: video-editor, transition-designer, text-effects, motion-graphics. Preencha um plano baseado em examples/four-scenes.json; valide com python3 scripts/toolkit.py plan CAMINHO.json. Para exemplo: quatro cenas de 2 s sobrepostas em 0,5 s = 6,5 s total, offsets 1,5 / 3 / 4,5.
4. Áudio: audio-engineer. Preserve voz, normalize conforme entrega; use apenas áudio autorizado.
5. Transcrição e legendas: speech-to-text e caption-designer. Gere SRT e JSON a partir de fala real; revise texto/timing e acentos.
6. Cor e acabamento: color-grading. Crie amostra e revise três transições, textos, som e legibilidade.
7. Exportação: render-engineer. Valide metadados com ffprobe e reproduza o arquivo de entrega. Quality-control: decodificação, revisão audiovisual e relatório.
8. Entregue em pasta separada: final.mp4, captions.srt, edit-plan.json, relatório.md e versões. Não modifique originais.
   
## Teste sem mídia externa
python3 scripts/toolkit.py smoke — gera quatro cores sintéticas, três transições, título animado, legenda artificial e áudio silencioso, verifica MP4 e descarta temporários. Não é teste de transcrição. Não exige APIs ou download de modelos.
