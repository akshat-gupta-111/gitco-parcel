import unittest
from parcel import shipping


class DeliveryTests(unittest.TestCase):
    def test_free_delivery(self):
        self.assertEqual(shipping(5000), 0)
        self.assertEqual(shipping(4999), 500)
        # Add a regression check here.
