import unittest
from core import parse_curl

class TestCurlTranslator(unittest.TestCase):
    def test_post_translation(self):
        r = parse_curl('curl https://api.io/items -H "X-Api: 123" --data-raw "{\"a\":1}"')
        self.assertEqual(r["method"], "POST")
        self.assertEqual(r["headers"]["X-Api"], "123")
        self.assertIn("httpx.request('POST'", r["python_httpx"])

if __name__ == "__main__":
    unittest.main()
