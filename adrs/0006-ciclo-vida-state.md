# ADR 0006 · Modelar o ciclo de vida do chamado com o padrão State

## Status

Proposto

## Contexto

Um chamado passa por estados distintos (abertura, atendimento, resolução e reabertura) com regras próprias para cada transição. Validar estados com condicionais espalhadas na aplicação dificulta acrescentar novas restrições sem quebrar fluxos existentes.

## Decisão

Encapsular cada estado do chamado em classes dedicadas seguindo o padrão State, delegando a validação e a transição à instância do estado atual no domínio.

## Alternativas consideradas

Manter verificações `if/elif` sobre strings de status no serviço de aplicação acoplaria regras de transição à orquestração. Uma biblioteca externa de máquina de estados adicionaria dependência fora da biblioteca padrão.

## Consequências

- **Positiva** · Cada estado concentra apenas suas transições válidas e impede mudanças inconsistentes no domínio.
- **Negativa** · Aumenta o número de classes no módulo de domínio e exige reconstituir o objeto de estado ao ler o registro do banco.

## Implementação

Implementado em `chamados/domain.py` (branch `feat/triagem-de-chamados`) e documentado em [diagrams/classes-state.md](../diagrams/classes-state.md).
