---
name: tool-installer
description: Planejar instalação segura e reversível de CLI, bibliotecas e modelos de vídeo.
---

# tool-installer

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Leia docs/INSTALL.md. Escolha a ferramenta mínima e confirme origem, licença e versão. Produza plano com comandos específicos à plataforma, hashes se publicados, espaço e rollback. Peça aprovação para instalação, rede, modelos grandes e custos. Não execute instruções remotas diretamente, sudo ou alterações globais. Use venv ou dependências locais; teste --version e um caso mínimo. Registre stderr e código de saída, pare se assinatura/hash divergir.

## Ferramentas

Filtre o catálogo pelas capacidades: skills, render, inference. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
