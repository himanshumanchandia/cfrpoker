import unittest
from cfrpoker.deals import kuhn_deals, leduc_deals


class DealTests(unittest.TestCase):
    def test_chance_probabilities(self):
        for deals in (kuhn_deals(), leduc_deals()):
            self.assertAlmostEqual(sum(p for _, p in deals), 1)
            self.assertTrue(all(p > 0 for _, p in deals))

    def test_leduc_multiplicity(self):
        deals = dict(leduc_deals())
        self.assertNotIn((0, 0, 0), deals)
        self.assertAlmostEqual(deals[0, 1, 2], 8 / 120)
        self.assertAlmostEqual(deals[0, 0, 1], 4 / 120)
