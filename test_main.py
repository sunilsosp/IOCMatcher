import unittest
from main import match
class TestIOC(unittest.TestCase):
    def test_domain(self):
        self.assertEqual(match([{"type":"domain","value":"example.test"}],[{"domain":"EXAMPLE.TEST."}])[0]["event_line"],1)
    def test_no_match(self):
        self.assertEqual(match([{"type":"ip","value":"192.0.2.1"}],[{"ip":"192.0.2.2"}]),[])
