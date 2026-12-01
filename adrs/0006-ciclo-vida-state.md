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
- **Negativa** · Aumenta o número de classes no módulo de domínio e exige manter o mapa entre o status persistido e a implementação que executa a transição.

## Implementação

Implementado no [PR #1](https://github.com/Silveira-k7/chamados-laboratorio/pull/1). O banco reconstrói o chamado com seu status. Ao avançar o chamado, o domínio seleciona a implementação correspondente no mapa `STATES`.

```python
    def advance(self, action: Action, note: str) -> "Ticket":
        next_status = STATES[self.status].transition(action, note.strip())
        return replace(self, status=next_status, version=self.version + 1)
```

[Ver delegação da transição no domínio](https://github.com/Silveira-k7/chamados-laboratorio/blob/dde43c9ca02c4584e898e59234092ab0829e34d2/chamados/domain.py#L41-L43).

[Ver estados concretos e mapa de seleção](https://github.com/Silveira-k7/chamados-laboratorio/blob/dde43c9ca02c4584e898e59234092ab0829e34d2/chamados/domain.py#L50-L79).

[Diagrama de classes do padrão State](../diagrams/classes-state.md).
