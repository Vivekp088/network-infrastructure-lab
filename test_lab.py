from lab import load, path, validate
import unittest


class Network(unittest.TestCase):
    def setUp(self):
        self.plan = load()

    def test_policy(self):
        self.assertEqual(path(self.plan,"Staff","Services"), "permitted")
        self.assertEqual(path(self.plan,"Guest","Services"), "policy denied")
        self.assertEqual(path(self.plan,"Guest","Internet"), "permitted")

    def test_default_is_not_local(self):
        self.plan["routes"].remove("10.20.0.96/28")
        self.assertEqual(path(self.plan,"Staff","Services"), "unexpected route")

    def test_missing_tag(self):
        self.plan["trunk"].remove(30)
        self.assertEqual(path(self.plan,"Staff","Services"), "destination VLAN missing")

    def test_reject_overlap(self):
        self.plan["segments"][1].update(network="10.20.0.32/27",gateway="10.20.0.33")
        with self.assertRaisesRegex(ValueError,"Overlapping"):
            validate(self.plan)

    def test_reserve_gateway(self):
        self.plan["segments"][-1]["hosts"] = 6
        with self.assertRaisesRegex(ValueError,"capacity"):
            validate(self.plan)

    def test_broadcast(self):
        self.plan["segments"][0]["gateway"] = "10.20.0.63"
        with self.assertRaisesRegex(ValueError,"gateway"):
            validate(self.plan)

    def test_duplicate(self):
        self.plan["segments"][0]["vlan"] = 20
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            validate(self.plan)
