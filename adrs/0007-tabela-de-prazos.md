# ADR 0007 · Descrever cada política de prazo por uma tabela de durações

## Status

Aceito. Substitui o [ADR 0005](0005-politicas.md).

## Contexto

O ADR 0005 escolheu o padrão Strategy para o prazo e manteve a escolha por chamado. A implementação do PR #1, porém, deixou duas formas diferentes de calcular o prazo. `RegularDeadline` somava horas inteiras de uma tabela, e `ExamDeadline` usava `if` encadeados sobre a gravidade, misturando minutos e horas. Cada política repetia a conta `abertura + duração`, e acrescentar uma gravidade exigia mexer em lógica, não em dados.

## Decisão

Manter a Strategy escolhida na abertura (parte do ADR 0005 que continua válida) e padronizar a forma de implementá-la. Uma classe base `TableDeadline` calcula `abertura + duração`, e cada política só declara seu nome e uma tabela `gravidade → timedelta`.

## Alternativas consideradas

- **Manter os `if` em `ExamDeadline`.** Descartada: é o code smell Switch Statements e cada nova gravidade pede edição de lógica.
- **Tabela de prazos em banco ou arquivo editável.** Descartada pelo mesmo motivo do ADR 0005: a configuração passaria a viver fora do repositório e sem revisão por PR.
- **Uma única classe com a política como parâmetro (`dict` de dicts).** Descartada: perde o tipo `DeadlinePolicy` e o nome da política usado na persistência.

## Consequências

- **Positiva** · Nova política ou nova gravidade é só dado. O serviço não muda (OCP) e todas as políticas respondem a todas as gravidades (LSP), o que os testes de `tests/test_deadlines.py` verificam.
- **Negativa** · Há um nível de herança a mais. Uma regra que não seja "abertura + duração fixa" (por exemplo, prazo só em horário comercial) não cabe na tabela e exigirá nova classe ou novo ADR.

## Implementação

[PR #7](https://github.com/Silveira-k7/chamados-laboratorio/pull/7).

```python
class TableDeadline:
    name: ClassVar[str]
    durations: ClassVar[dict[Severity, timedelta]]

    def deadline(self, severity: Severity, opened_at: datetime) -> datetime:
        return opened_at + self.durations[severity]
```

[Ver código em `chamados/application.py`](https://github.com/Silveira-k7/chamados-laboratorio/blob/a075f982a7eabad6140b68eafddc52c6478a1edf/chamados/application.py#L32-L39).

[Diagrama de classes do padrão Strategy](../diagrams/classes-strategy.md).
