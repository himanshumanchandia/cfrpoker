import unittest
from cfrpoker.games import Kuhn


class KuhnTests(unittest.TestCase):
    def test_payoffs(self):
        state = Kuhn((0, 2))
        self.assertEqual(state.step("x").step("x").utility(), -1)
        self.assertEqual(state.step("b").step("f").utility(), 1)
        self.assertEqual(state.step("x").step("b").step("f").utility(), -1)
        self.assertEqual(state.step("b").step("c").utility(), -2)

    def test_hidden_card(self):
        self.assertEqual(Kuhn((0, 1)).infoset(), Kuhn((0, 2)).infoset())
