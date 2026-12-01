# Guia de contribuição

Toda alteração entra na `main` por Pull Request revisado por pelo menos um colega.

## Fluxo
1. Crie uma branch a partir da `main`.
2. Faça commits pequenos e descritivos.
3. Abra um PR para a `main` e peça revisão de alguém do grupo.
4. Após aprovação e com a pipeline passando, faça o merge.

## Branches
Use os prefixos `feat/`, `fix/`, `docs/`, `test/` ou `refactor/`.
Ex.: `docs/adr-0006`, `test/atomicidade-do-historico`.

## Commits
Formato `tipo(escopo): descrição`, seguindo Conventional Commits.
Ex.: `docs(adr): registra ADR 0006 sobre ciclo de vida com padrao State`.

## Pull Requests
Todo PR deve ter: **O que muda**, **Por quê** e **Como testar**.

## Decisões arquiteturais
Registre decisões relevantes como ADRs numeradas em `adrs/`.
