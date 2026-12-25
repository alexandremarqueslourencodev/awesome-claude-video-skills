# Testes e compatibilidade

Execute na raiz: python3 scripts/toolkit.py validate; python3 scripts/toolkit.py plan examples/four-scenes.json; python3 scripts/toolkit.py doctor; python3 scripts/toolkit.py smoke. Teste adaptadores com sync TARGET --destination /pasta/temporaria, depois --apply. O adaptador recusa sobrescrever arquivos divergentes. Não há download ou instalação automática. Testes de modelos ASR, serviços de terceiros, Mac Intel/Catalina, Windows, clientes nativos e revisão visual real precisam ser feitos no ambiente de destino.

## Evidência local — 2026-12-25

- Linux x86_64, Python 3.12.16, FFmpeg/ffprobe 7.1.6, Git 2.56.1, Node 24.24.0.
- validate: PASS (36 ferramentas, 16 skills, espelhos iguais).
- plan: PASS (4 cenas, 3 transições, 6,5 s).
- smoke: PASS (320x180, fade/slideleft/wipeup, drawtext, SRT burn-in, áudio AAC silencioso; ffprobe e decodificação sem erros).
- sync: PASS, seis alvos em dry-run e apply em diretórios temporários; conflito recusado.
- Sem instalação de ferramentas externas nem teste de ASR real, execução nativa dos harnesses, revisão visual humana ou validação de Mac/Windows.
