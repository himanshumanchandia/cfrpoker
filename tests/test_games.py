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


from cfrpoker.games import Leduc


class LeducTests(unittest.TestCase):
    def test_bet_cap_and_round_transition(self):
        s = Leduc((0, 1, 2)).step("r").step("r")
        self.assertEqual(s.actions(), ("f", "c"))
        self.assertEqual(s.committed, (3, 5))
        s = s.step("c")
        self.assertEqual((s.street, s.player, s.paid, s.committed), (1, 0, (0, 0), (5, 5)))
        self.assertEqual(s.step("r").committed, (9, 5))

    def test_checks_advance_street(self):
        s = Leduc((0, 1, 2)).step("x").step("x")
        self.assertEqual(s.street, 1)
        self.assertTrue(s.step("x").step("x").terminal)
