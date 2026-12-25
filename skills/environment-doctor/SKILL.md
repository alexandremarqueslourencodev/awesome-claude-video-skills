---
name: environment-doctor
description: Diagnosticar sistema, CPU, GPU, memória e dependências antes de editar vídeos.
---

# environment-doctor

Leia AGENTS.md e catalog.json na raiz da biblioteca. Se copiada para outro projeto, use a cópia da biblioteca como referência; não presuma que o catálogo esteja nesse projeto.

## Procedimento

Execute python scripts/toolkit.py doctor (ou python3). Registre versão e disponibilidade, não credenciais. Compare arquitetura/versão de OS com documentação da release, inclusive Intel antigo. Verifique espaço livre, codecs, fontes, filtros e limites. Não recomende GPU inexistente. Diferencie presente, ausente, incompatível e não testado. Saída: environment.json e lista de bloqueios.

## Ferramentas

Filtre o catálogo pelas capacidades: render, transcription. Confirme versões, disponibilidade e licença antes de usar.

## Critérios de aceite

Registre entradas autorizadas, escolhas, versões, arquivos produzidos, testes efetuados e bloqueios. Não afirme execução que não ocorreu.
