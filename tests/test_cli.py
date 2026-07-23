import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from cfrpoker.cli import main


class CliTests(unittest.TestCase):
    def test_train_evaluate(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "strategy.json"
            stream = io.StringIO()
            with contextlib.redirect_stdout(stream):
                main(["train", "--game", "kuhn", "--iterations", "25", "--output", str(path)])
                main(["evaluate", str(path)])
            self.assertTrue(path.exists())
            self.assertIn("Exploitability:", stream.getvalue())
