import tempfile
import unittest
from pathlib import Path

from eventos import EventStore


class EventsTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.path = Path(temporary.name) / "events.sqlite"
        self.store = EventStore(self.path)

    def test_pending_survives_reopening(self):
        self.store.publish("first", "event")
        self.assertEqual(EventStore(self.path).pending("mobile"), [("first", "event")])

    def test_confirmation_is_persistent_and_scoped_to_consumer(self):
        self.store.publish("first", "event")
        self.assertTrue(self.store.acknowledge("mobile", "first"))
        reopened = EventStore(self.path)
        self.assertFalse(reopened.acknowledge("mobile", "first"))
        self.assertEqual(reopened.pending("mobile"), [])
        self.assertEqual(reopened.pending("watch"), [("first", "event")])

    def test_repeated_publication_keeps_original_and_preserves_order(self):
        self.store.publish("z", "one")
        self.store.publish("z", "one")
        self.store.publish("a", "two")
        with self.assertRaises(ValueError):
            self.store.publish("z", "changed")
        self.assertEqual(self.store.pending("mobile"), [("z", "one"), ("a", "two")])

    def test_unknown_event_cannot_be_acknowledged(self):
        with self.assertRaises(ValueError):
            self.store.acknowledge("mobile", "missing")
