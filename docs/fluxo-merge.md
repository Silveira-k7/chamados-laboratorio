# Estratégia de Merge

O repositório `chamados-laboratorio` utiliza exclusivamente a estratégia **Squash and merge** para integrar alterações na branch `main`.

## Funcionamento no projeto

- **Integração atômica:** Ao concluir uma Pull Request,
 todos os commits intermediários da branch de origem são condensados em um único commit na `main`,
 identificado pelo título da PR e seu número de referência.
- **Histórico linear:** A restrição a uma única estratégia elimina commits de merge paralelos (*merge commits*),
mantendo a linha do tempo da `main` sequencial e facilitando o rastreamento entre documentação, ADRs e código.
- **Critérios para integração:** O botão **Squash and merge** é habilitado somente após a aprovação de outro integrante do grupo e a execução sem erros do workflow de qualidade (`.github/workflows/qualidade.yml`),
 que valida lint (`ruff check`), formatação (`ruff format --check`) e testes unitários (`unittest`).
