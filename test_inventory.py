import unittest
from inventory import reserve, needs_reorder

class InventoryTests(unittest.TestCase):
    def test_exact_stock(self): self.assertEqual(reserve(10, 10), 0)
    def test_partial(self): self.assertEqual(reserve(10, 3), 7)
    def test_excess(self):
        with self.assertRaises(ValueError): reserve(10, 11)
    def test_zero(self):
        with self.assertRaises(ValueError): reserve(10, 0)
    def test_negative(self):
        with self.assertRaises(ValueError): reserve(10, -1)
    def test_threshold(self): self.assertTrue(needs_reorder(5, 5))
    def test_below(self): self.assertTrue(needs_reorder(4, 5))
    def test_above(self): self.assertFalse(needs_reorder(6, 5))
