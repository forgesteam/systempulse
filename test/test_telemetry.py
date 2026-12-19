import unittest
from monitor.telemetry import snapshot
class TestTelemetry(unittest.TestCase):
    def test_snapshot(self):
        d=snapshot()
        self.assertIn("ram",d)
        self.assertTrue(0 <= d["cpu"] <= 100)
        self.assertIsInstance(d["processes"],list)
