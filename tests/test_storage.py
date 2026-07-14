import json
import tempfile
import unittest
from pathlib import Path
import numpy as np
from cfrpoker.solver import Solver
from cfrpoker.storage import load_strategy, save_strategy


class StorageTests(unittest.TestCase):
    def test_roundtrip(self):
        s = Solver("kuhn", "cfr+")
        p = s.train(50)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "policy.json"
            save_strategy(path, s.tree, p)
            tree, loaded = load_strategy(path)
            self.assertEqual(tree.keys, s.tree.keys)
            np.testing.assert_array_equal(loaded, p)

    def test_reject_invalid_actions(self):
        s = Solver("kuhn")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "policy.json"
            save_strategy(path, s.tree, s.average_strategy())
            data = json.loads(path.read_text())
            data["strategy"][s.tree.keys[0]]["illegal"] = 1
            path.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                load_strategy(path)
