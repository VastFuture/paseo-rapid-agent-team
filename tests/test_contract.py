import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class TeamContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads((ROOT / "team.config.json").read_text())

    def test_roles_are_unique_and_have_boundaries(self):
        roles = self.config["roles"]
        names = [role["name"] for role in roles]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(
            {"rapid-lead", "rapid-scout", "rapid-builder", "rapid-ui-builder", "rapid-reviewer"},
            set(names),
        )
        for role in roles:
            for field in ("purpose", "write_scope", "can_spawn_agents", "read_only", "provider"):
                self.assertIn(field, role)

    def test_tiers_have_safe_limits(self):
        tiers = self.config["tiers"]
        self.assertEqual({"fast", "standard", "strict"}, set(tiers))
        self.assertEqual(1, tiers["fast"]["max_builders"])
        self.assertLessEqual(tiers["standard"]["max_builders"], 2)
        self.assertTrue(tiers["strict"]["requires_heterogeneous_review"])

    def test_delegation_contract_is_complete(self):
        self.assertEqual(
            {"outcome", "owns", "context", "do_not", "verify", "return"},
            set(self.config["delegation_contract"]),
        )

    def test_safety_rules_exist(self):
        safety = self.config["safety"]
        self.assertTrue(safety["parallel_write_ownership_must_be_disjoint"])
        self.assertIn("git_reset", safety["worker_may_not"])
        self.assertIn(".env", safety["forbidden_repository_inputs"])

    def test_no_credentials_or_absolute_local_paths(self):
        raw = (ROOT / "team.config.json").read_text()
        self.assertNotRegex(raw, r"(?:ghp_|sk-[A-Za-z0-9]{10,})")
        self.assertNotRegex(raw, r"(?:/home/|/Users/|[A-Za-z]:\\)")


if __name__ == "__main__":
    unittest.main()
