import json
import unittest
from onefeedapi import Tools


class TestReport(unittest.TestCase):
    def rank(self, rows):
        return json.loads(Tools().rank_notes(json.dumps({"data": {"items": rows}})))

    def test_duplicate(self):
        row = {"id": "1", "metrics": {"likes": 1, "comments": 0}, "text": "PRIVATE"}
        result = self.rank([row, row, {}, {"metrics": {"likes": True, "comments": 0}}])
        self.assertEqual((result["duplicates"], result["missing"]), (1, 2))
        self.assertNotIn("PRIVATE", str(result))
        self.assertEqual(result["ranked"][0]["engagement"], 1)

    def test_limit(self):
        rows = [{"metrics": {"likes": n, "comments": 2}} for n in range(15)]
        self.assertEqual([x["index"] for x in self.rank(rows)["ranked"]], list(range(14, 4, -1)))

    def test_error(self):
        for val in ("{}", "bad", '{"code":"error","data":{"items":[]}}'):
            with self.assertRaises(ValueError):
                Tools().rank_notes(val)
        self.assertEqual(self.rank([])["ranked"], [])
