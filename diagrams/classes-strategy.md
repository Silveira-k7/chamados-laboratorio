# Classes · Strategy

```mermaid
classDiagram
    TicketService ..> DeadlinePolicy : recebe na abertura
    DeadlinePolicy <|.. TableDeadline
    TableDeadline <|-- RegularDeadline
    TableDeadline <|-- ExamDeadline
    class DeadlinePolicy {
        <<interface>>
        +deadline(severity, opened_at) datetime
    }
    class TableDeadline {
        +name str
        +durations dict
        +deadline(severity, opened_at) datetime
    }
    class RegularDeadline {
        +name = regular
    }
    class ExamDeadline {
        +name = prova
    }
    class TicketService {
        +open(room, title, severity, policy) Ticket
    }
```
