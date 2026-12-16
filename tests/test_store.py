import sqlite3
import tempfile
import unittest
from pathlib import Path

from printwatch import store


class StoreTest(unittest.TestCase):
    def test_seed_and_annotations(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "practice.sqlite"
            db = store.connect(path)
            try:
                rows = [r for s in store.SESSIONS for r in store.frames(db, s)]
                self.assertEqual(len(rows), 30)
                self.assertTrue(all((store.FRAMES / r["image_ref"]).is_file() for r in rows))
                self.assertEqual(sum(r["reason"] is not None for r in rows), 5)
                self.assertTrue(all(r["label"] is None for r in rows))
                store.save(db, "B01", "unclear")
                store.save(db, "B01", "normal")
                with self.assertRaises(sqlite3.IntegrityError):
                    store.save(db, "Z99", "normal")
                with self.assertRaises(sqlite3.IntegrityError):
                    store.save(db, "A02", "invalid")
            finally:
                db.close()
            db = store.connect(path)
            try:
                self.assertEqual(store.frames(db, "B")[0]["label"], "normal")
                self.assertEqual(db.execute("SELECT COUNT(*) FROM annotations").fetchone()[0], 1)
            finally:
                db.close()
