import unittest
from synthetic_value_presence_shift import run
fixture = {'field': 'x', 'reference': [{}, {'x': 0}], 'generated': [{'x': None}, {'x': 0}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'reference': {'absent': 1, 'null': 0, 'present_value': 1}, 'generated': {'absent': 0, 'null': 1, 'present_value': 1}})
    def test_boundary(self):
        self.assertEqual(run({'field': 'x', 'reference': [], 'generated': []}), {'reference': {'absent': 0, 'null': 0, 'present_value': 0}, 'generated': {'absent': 0, 'null': 0, 'present_value': 0}})
