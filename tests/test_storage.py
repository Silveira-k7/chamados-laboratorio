import sqlite3
import unittest
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

from chamados.application import RegularDeadline, TicketService
from chamados.domain import Action, Severity, Status
from chamados.storage import SqliteTickets


class HistoryAtomicityTest(unittest.TestCase):
    def setUp(self):
        directory = self.enterContext(TemporaryDirectory())
        database = Path(directory) / "chamados.sqlite3"
        self.connection = self.enterContext(closing(sqlite3.connect(database)))
        storage = SqliteTickets(self.connection)
        self.observer = self.enterContext(closing(sqlite3.connect(database)))
        self.persisted = SqliteTickets(self.observer)
        self.service = TicketService(
            storage, storage, lambda: datetime(2026, 11, 24, 12, tzinfo=UTC)
        )

    def reject_history_inserts(self):
        self.connection.execute(
            """
            CREATE TEMP TRIGGER reject_history BEFORE INSERT ON history
            BEGIN
                SELECT RAISE(ABORT, 'falha no histórico');
            END
            """
        )

    def open_ticket(self):
        return self.service.open("Lab 3", "Projetor sem imagem", Severity.HIGH, RegularDeadline())

    def test_open_rolls_back_when_history_insert_fails(self):
        self.reject_history_inserts()

        with self.assertRaisesRegex(sqlite3.IntegrityError, "falha no histórico"):
            self.open_ticket()

        self.assertFalse(self.connection.in_transaction)
        self.assertEqual(self.observer.execute("SELECT COUNT(*) FROM tickets").fetchone()[0], 0)
        self.assertEqual(self.observer.execute("SELECT COUNT(*) FROM history").fetchone()[0], 0)

    def test_advance_rolls_back_when_history_insert_fails_and_can_be_retried(self):
        ticket = self.open_ticket()
        initial_history = self.persisted.history(ticket.id)
        self.reject_history_inserts()

        with self.assertRaisesRegex(sqlite3.IntegrityError, "falha no histórico"):
            self.service.advance(ticket.id, Action.START, "Visita")

        self.assertFalse(self.connection.in_transaction)
        self.assertEqual(self.persisted.get(ticket.id), ticket)
        self.assertEqual(self.persisted.history(ticket.id), initial_history)

        self.connection.execute("DROP TRIGGER reject_history")
        updated = self.service.advance(ticket.id, Action.START, "Visita")

        self.assertEqual(updated.status, Status.IN_PROGRESS)
        self.assertEqual(updated.version, ticket.version + 1)
        self.assertEqual(self.persisted.get(ticket.id), updated)
        history = self.persisted.history(ticket.id)
        self.assertEqual(history[:-1], initial_history)
        self.assertEqual((history[-1].status, history[-1].note), (Status.IN_PROGRESS, "Visita"))
