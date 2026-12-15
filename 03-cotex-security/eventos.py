"""Cola de eventos ficticios con confirmación persistente."""

import json
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path


class EventStore:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as connection, connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS events (
                    seq INTEGER PRIMARY KEY,
                    event_id TEXT UNIQUE NOT NULL,
                    message TEXT NOT NULL
                )
            """)
            connection.execute("""
                CREATE TABLE IF NOT EXISTS receipts (
                    consumer TEXT NOT NULL,
                    event_seq INTEGER NOT NULL REFERENCES events(seq),
                    PRIMARY KEY (consumer, event_seq)
                )
            """)

    def publish(self, event_id, message):
        with closing(sqlite3.connect(self.path)) as connection, connection:
            connection.execute(
                "INSERT INTO events(event_id, message) VALUES (?, ?) ON CONFLICT(event_id) DO NOTHING",
                (event_id, message),
            )
            previous = connection.execute(
                "SELECT message FROM events WHERE event_id = ?", (event_id,)
            ).fetchone()[0]
            if previous != message:
                raise ValueError("Un identificador de evento conserva su contenido original")

    def pending(self, consumer):
        with closing(sqlite3.connect(self.path)) as connection:
            return connection.execute("""
                SELECT event_id, message FROM events
                WHERE NOT EXISTS (
                    SELECT 1 FROM receipts WHERE event_seq = events.seq AND consumer = ?
                )
                ORDER BY seq
            """, (consumer,)).fetchall()

    def acknowledge(self, consumer, event_id):
        with closing(sqlite3.connect(self.path)) as connection, connection:
            event = connection.execute(
                "SELECT seq FROM events WHERE event_id = ?", (event_id,)
            ).fetchone()
            if event is None:
                raise ValueError("Evento desconocido")
            receipt = connection.execute(
                "INSERT INTO receipts VALUES (?, ?) ON CONFLICT DO NOTHING",
                (consumer, event[0]),
            )
            return receipt.rowcount == 1


def main():
    with tempfile.TemporaryDirectory() as temporary:
        path = Path(temporary) / "eventos.sqlite"
        initial = EventStore(path)
        initial.publish("DEMO-01", "Revisar el estado de una tarea ficticia")
        before = initial.pending("movil-demo")

        reconnected = EventStore(path)
        after = reconnected.pending("movil-demo")
        first = reconnected.acknowledge("movil-demo", "DEMO-01")
        repeated = reconnected.acknowledge("movil-demo", "DEMO-01")
        print(json.dumps({
            "pendientes_antes": len(before),
            "pendientes_al_reconectar": len(after),
            "confirmacion_registrada": first,
            "repeticion_creo_otro_acuse": repeated,
            "pendientes_despues": len(reconnected.pending("movil-demo")),
            "pendientes_reloj_demo": len(reconnected.pending("reloj-demo")),
        }, indent=2))


if __name__ == "__main__":
    main()
