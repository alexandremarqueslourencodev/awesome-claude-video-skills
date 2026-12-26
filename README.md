# Awesome Claude Video Skills

Curadoria em português de **skills para agentes de código**, frameworks e ferramentas para produção audiovisual: do roteiro à composição, transcrição, edição e renderização final.

> Para Claude Code, Codex e outros agentes compatíveis com skills. Verifique o suporte específico de cada agente antes de instalar. Este projeto cataloga recursos externos; não é afiliado a seus mantenedores.

## Destaque principal — OpenMontage

**[OpenMontage](https://github.com/OpenMontageInc/OpenMontage)** — prioridade para produção audiovisual completa com agentes de IA: roteiro, animação, narração, montagem e renderização. Código aberto AGPL-3.0; provedores e infraestrutura podem gerar custos.

- Use como candidato principal para orquestração de vídeos completos; mantenha FFmpeg, Remotion e HyperFrames como alternativas conforme o ambiente.
- Consulte a documentação upstream, confirme requisitos, versões e provedores gratuitos antes de instalar.
- Execute diagnóstico e render curto antes de processar mídia real. A instalação do OpenMontage ainda não foi testada nesta biblioteca.
- Integração: [catálogo](catalog.json), [workflow completo](workflows/video-completo.md) e [protocolo de agentes](AGENTS.md).

## Navegação

- [Escolha sua stack](#escolha-sua-stack)
- [Skills de vídeo](#skills-de-vídeo)
- [Skills da comunidade](#skills-da-comunidade)
- [Ferramentas complementares](#ferramentas-complementares)
- [Fluxos de produção](#fluxos-de-produção)
- [Boas práticas](#boas-práticas)

## Escolha sua stack

| Objetivo | Stack inicial | Tecnologias |
| --- | --- | --- |
| Produção audiovisual completa com agentes | [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Python, orquestração |
| Vídeos a partir de HTML | [HyperFrames](https://github.com/heygen-com/hyperframes) | HTML, CSS, JavaScript |
| Motion graphics parametrizáveis | [Remotion](https://github.com/remotion-dev/remotion) | React, TypeScript |
| Shorts a partir de gravações | [OpenShorts](https://github.com/mutonby/openshorts) | Automação, transcrição, reenquadramento |
| Legendas e transcrição local | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) ou [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | C/C++ ou Python |
| Conversão e acabamento via terminal | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | CLI |

## Skills de vídeo

As linhas abaixo direcionam para **diretórios ou arquivos reais das skills** nos seus repositórios upstream.

### HyperFrames — HTML para vídeo

Fonte: [repositório oficial](https://github.com/heygen-com/hyperframes) (Apache-2.0) · [diretório de skills](https://github.com/heygen-com/hyperframes/tree/main/skills).

| Skill | Uso |
| --- | --- |
| [hyperframes](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md) | Criação de composições e vídeos com HyperFrames. |
| [hyperframes-cli](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-cli/SKILL.md) | Trabalho com a CLI do framework. |
| [media-use](https://github.com/heygen-com/hyperframes/blob/main/skills/media-use/SKILL.md) | Integração de recursos de mídia em composições. |
| [slideshow](https://github.com/heygen-com/hyperframes/blob/main/skills/slideshow/SKILL.md) | Apresentações e sequências de slides em vídeo. |
| [remotion-to-hyperframes](https://github.com/heygen-com/hyperframes/blob/main/skills/remotion-to-hyperframes/SKILL.md) | Orientações para migrar um projeto próprio do Remotion para HyperFrames. |

### Remotion — React para vídeo

Fonte: [plugin oficial para Claude Code](https://github.com/remotion-dev/claude-code-plugin) · [diretório de skills](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills). Confira a [licença e condições de uso do Remotion](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md) antes de distribuir ou comercializar projetos.

| Skill | Uso |
| --- | --- |
| [remotion-create](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills/remotion-create) | Começar uma composição ou projeto Remotion. |
| [remotion-best-practices](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills/remotion-best-practices) | Convenções de composição e implementação. |
| [remotion-captions](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills/remotion-captions) | Legendas e textos sincronizados. |
| [remotion-elements](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills/remotion-elements) | Componentes e elementos visuais. |
| [remotion-multimedia](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills/remotion-multimedia) | Manipulação de recursos multimídia em vídeos. |
| [remotion-studio](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills/remotion-studio) | Trabalho com o ambiente de pré-visualização. |
| [remotion-render](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills/remotion-render) | Renderização e exportação. |
| [remotion-license](https://github.com/remotion-dev/claude-code-plugin/tree/main/skills/remotion-license) | Entender as condições de licenciamento. |

### OpenShorts — cortes de vídeos

Fonte: [OpenShorts](https://github.com/mutonby/openshorts) (MIT).

| Skill | Uso |
| --- | --- |
| [openshorts](https://github.com/mutonby/openshorts/blob/main/skills/openshorts/SKILL.md) | Fluxo assistido para analisar e gerar clipes curtos a partir de gravações próprias ou autorizadas. |

## Skills da comunidade

[HyperFrames Community Skills](https://github.com/heygen-com/hyperframes-community-skills) (Apache-2.0) mantém fluxos especializados. Comece lendo a documentação de cada diretório:

| Skill | Especialidade |
| --- | --- |
| [camera-3d-captions](https://github.com/heygen-com/hyperframes-community-skills/tree/master/skills/camera-3d-captions) | Legendas em composição com câmera 3D. |
| [day-in-my-life](https://github.com/heygen-com/hyperframes-community-skills/tree/master/skills/day-in-my-life) | Edição em formato de relato do dia a dia. |
| [p5-paint-animation](https://github.com/heygen-com/hyperframes-community-skills/tree/master/skills/p5-paint-animation) | Animação procedural com p5. |
| [session-story](https://github.com/heygen-com/hyperframes-community-skills/tree/master/skills/session-story) | Narrativa visual de uma sessão. |
| [vox-explainer](https://github.com/heygen-com/hyperframes-community-skills/tree/master/skills/vox-explainer) | Estrutura de vídeo explicativo: desenvolva sua própria direção visual. |

## Ferramentas complementares

| Categoria | Projeto | Função |
| --- | --- | --- |
| Conversão | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Processamento e conversão por CLI. |
| Transcrição | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Transcrição local com C/C++. |
| Transcrição | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Implementação otimizada em Python/CTranslate2. |
| Cortes | [Auto-Editor](https://github.com/WyattBlue/auto-editor) | Automatização de cortes por CLI. |
| Cortes | [LosslessCut](https://github.com/mifi/lossless-cut) | Recorte sem recodificação quando possível. |
| Edição | [Rescript](https://github.com/wassgha/rescript) | Editor baseado em transcrição no navegador. |
| Edição | [Shotcut](https://github.com/mltframework/shotcut) | Edição em timeline. |
| Edição | [Kdenlive](https://github.com/KDE/kdenlive) | Edição não linear com várias trilhas. |
| 3D | [Blender](https://github.com/blender/blender) | Modelagem, animação e composição 3D. |

## Fluxos de produção

### Vídeo explicativo ou anúncio original

1. **Pré-produção:** documente público, mensagem, roteiro, cenas e fontes de mídia autorizadas.
2. **Composição:** escolha HyperFrames **ou** Remotion e a skill correspondente.
3. **Prévia:** construa uma cena curta de teste; revise clareza visual e legibilidade.
4. **Render:** use as instruções do framework para a versão instalada.
5. **Qualidade:** assista ao arquivo final e confira duração, áudio, fontes e sincronismo.

### Cortes verticais com legenda

1. Importe sua gravação ou mídia autorizada.
2. Transcreva localmente ou com um serviço permitido.
3. Use OpenShorts ou selecione trechos com o Auto-Editor.
4. Revise os cortes e as legendas; não retire falas do contexto.
5. Exporte no formato de entrega e reproduza o resultado.

## Boas práticas

- Leia a skill e o README original antes de autorizar comandos ou instalar dependências.
- Instale apenas a skill que for usar; confira permissões de terminal, scripts, ferramentas e acesso a arquivos.
- Use ambientes de teste, variáveis locais e nunca inclua segredos em repositórios.
- Confirme as licenças do framework, dos modelos, das fontes, das imagens e do áudio.
- Teste compatibilidade com sistema, arquitetura, RAM, armazenamento e GPU. Modelos locais e render podem ser pesados; comece com vídeos curtos.
- Licença aberta não significa que todos os serviços, modelos ou renderizações são gratuitos.
- A data de conferência dos links é **25/12/2026**. Existência e diretórios verificados no GitHub; não é certificação de segurança, instalação ou execução.

## Contribuição

Adicione recursos de vídeo com URL upstream, categoria, finalidade, tipo (skill/framework/CLI), licença consultada e requisitos ou limitações relevantes. Prefira links oficiais e não duplique entradas. Não inclua chaves, arquivos pessoais ou recursos de mídia sem autorização.

## Biblioteca operacional v2 para agentes

- [AGENTS.md](AGENTS.md) — ponto de entrada universal.
- [Catálogo JSON](catalog.json) — 36 ferramentas verificadas por metadados do GitHub; 16 skills próprias.
- [Skills](skills/) e [.agents/skills](.agents/skills/) — instruções canônicas e espelhos.
- [Adaptadores de harnesses](docs/HARNESSES.md) e [instalação segura](docs/INSTALL.md).
- [Workflow completo](workflows/video-completo.md), [shorts](workflows/shorts.md), [desenvolvimento](workflows/development.md).
- [Testes e compatibilidade](docs/TESTING.md).

Execute na raiz: python3 scripts/toolkit.py validate; python3 scripts/toolkit.py doctor; python3 scripts/toolkit.py plan examples/four-scenes.json. O smoke test usa FFmpeg já instalado e mídia sintética, sem APIs. Nenhuma instalação automática.
