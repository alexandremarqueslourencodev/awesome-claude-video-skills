# Adaptadores de harness

A fonte canônica são skills/ e AGENTS.md. A cópia .agents/skills/ é idêntica e permite descoberta onde o cliente documenta esse caminho. O script sync prepara cópias apenas no destino explícito, sem rede e sem sobrescrever skills divergentes.

| Cliente | Entrada | Skills | Fonte oficial |
|---|---|---|---|
| Codex | AGENTS.md | .agents/skills | https://developers.openai.com/codex/skills |
| Claude Code | CLAUDE.md | .claude/skills | https://code.claude.com/docs/en/skills |
| OpenCode | AGENTS.md | .opencode/skills | https://opencode.ai/docs/skills/ |
| Gemini CLI | GEMINI.md | .gemini/skills ou .agents/skills | https://geminicli.com/docs/cli/skills/ |
| Antigravity | Leia AGENTS.md manualmente se necessário | .agents/skills | https://antigravity.google/docs/skills/ |
| Cursor | Leia AGENTS.md manualmente se necessário | .cursor/skills (confirme versão/configuração) | https://cursor.com/docs |
| ChatGPT, DeepSeek, Muse, Hermes, outros | Forneça URL, clone ou anexe arquivos autorizados | Leitura manual quando não houver suporte nativo | Consulte documentação da versão |

A descoberta nativa não foi executada em nenhum dos clientes nesta entrega; arquivos e adaptador foram testados localmente. Um modelo isolado sem terminal não instala nem renderiza; um ChatGPT conectado ao repositório pode ler arquivos conforme permissões. Para DeepSeek e outros provedores, o harness determina a capacidade, não o nome do modelo.

## Como disponibilizar
Na pasta da biblioteca: python3 scripts/toolkit.py sync claude --destination /caminho/do/projeto
O padrão é dry-run. Revise a lista, substitua destino pelo workspace correto e acrescente --apply quando autorizado.
Target: codex, antigravity, gemini, claude, opencode, cursor.
Reinicie/recarregue o cliente e confirme que uma skill aparece na listagem ou que consegue ler o SKILL.md. Não substitua regras existentes do projeto. Inclua o caminho absoluto/localização da biblioteca e solicite leitura do AGENTS.md.
