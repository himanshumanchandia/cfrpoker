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

    def test_showdown_pair_beats_high_card(self):
        s = Leduc((0, 2, 0))
        for a in "xxxx":
            s = s.step(a)
        self.assertEqual(s.utility(), 1)

    def test_raise_fold_chip_accounting(self):
        self.assertEqual(Leduc((0, 2, 1)).step("r").step("f").utility(), 1)
        s = Leduc((0, 2, 1)).step("r").step("c").step("r").step("c")
        self.assertEqual(s.utility(), -7)

    def test_tie(self):
        s = Leduc((1, 1, 0))
        for a in "xxxx":
            s = s.step(a)
        self.assertEqual(s.utility(), 0)

    def test_information_hides_private_and_unrevealed_cards(self):
        a, b = Leduc((0, 1, 2)), Leduc((0, 2, 1))
        self.assertEqual(a.infoset(), b.infoset())
        self.assertNotEqual(a.step("x").step("x").infoset(), b.step("x").step("x").infoset())
