import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "scan_history.py"


class ScanHistoryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "state.db"
        self.out = Path(self.tmp.name) / "out.md"

    def tearDown(self):
        self.tmp.cleanup()

    def _make_db(self, seed):
        con = sqlite3.connect(self.db)
        con.executescript(
            """CREATE TABLE sessions (id TEXT PRIMARY KEY, parent_session_id TEXT, title TEXT,
                 started_at TEXT, archived INTEGER, hidden INTEGER, message_count INTEGER);
               CREATE TABLE messages (id INTEGER PRIMARY KEY, session_id TEXT, role TEXT,
                 content TEXT, timestamp REAL);"""
        )
        if seed:
            con.executescript(
                """INSERT INTO sessions VALUES ('root', '', 'Root chat', '2026-12-01', 0, 0, 2);
                   INSERT INTO sessions VALUES ('child', 'root', 'Branch chat', '2026-12-02', 0, 0, 2);
                   INSERT INTO sessions VALUES ('grand', 'child', 'Deep branch', '2026-12-03', 1, 0, 1);
                   INSERT INTO messages (session_id, role, content, timestamp) VALUES ('root', 'user', 'Please use a table next time', 1.0);
                   INSERT INTO messages (session_id, role, content, timestamp) VALUES ('root', 'user', 'What is the status', 1.1);
                   INSERT INTO messages (session_id, role, content, timestamp) VALUES ('child', 'user', 'No, I meant the short version', 2.0);
                   INSERT INTO messages (session_id, role, content, timestamp) VALUES ('grand', 'assistant', 'Sure thing', 3.1);"""
            )
            con.execute(
                "INSERT INTO messages (session_id, role, content, timestamp) VALUES (?, ?, ?, ?)",
                ('grand', 'user', 'I prefer bullet points, not paragraphs. ' + 'x' * 500, 3.0),
            )
        con.commit()
        con.close()

    def _run(self):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--db", str(self.db), "--out", str(self.out)],
            capture_output=True, text=True, timeout=60,
        )

    def test_tree_and_candidates(self):
        self._make_db(seed=True)
        r = self._run()
        self.assertEqual(r.returncode, 0, r.stderr)
        out = self.out.read_text()
        self.assertIn("Sessions: **3** threads (1 roots, 2 branch/sub-thread)", out)
        self.assertIn("candidates: **3**", out)
        self.assertIn("session `child`", out)
        self.assertIn("session `grand`", out)
        self.assertNotIn("What is the status", out)
        self.assertNotIn("x" * 300, out)

    def test_empty_db(self):
        self._make_db(seed=False)
        r = self._run()
        self.assertEqual(r.returncode, 0, r.stderr)
        out = self.out.read_text()
        self.assertIn("Sessions: **0** threads", out)
        self.assertIn("candidates: **0**", out)

    def test_missing_db(self):
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--db", str(self.db) + ".nope"],
            capture_output=True, text=True,
        )
        self.assertEqual(r.returncode, 2)
        self.assertIn("state.db not found", r.stderr)


if __name__ == "__main__":
    unittest.main()
