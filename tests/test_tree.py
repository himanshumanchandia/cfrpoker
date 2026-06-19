import unittest
from cfrpoker.tree import GameTree


class TreeTests(unittest.TestCase):
    def test_kuhn_information_sets(self):
        tree = GameTree("kuhn")
        self.assertEqual(len(tree.keys), 12)
        self.assertEqual(len(tree.roots), 6)

    def test_leduc_tree_information_sets(self):
        tree = GameTree("leduc")
        self.assertGreater(len(tree.keys), 100)
        self.assertTrue(all(len(n.children) == len(tree.actions[n.info])
                            for n in tree.nodes if n.player >= 0))
