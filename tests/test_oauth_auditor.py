import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from oauth_auditor import rule_based_check

class TestOAuthAuditor(unittest.TestCase):
    def test_rule_based_check(self):
        scopes_safe = ["public_profile", "read:user"]
        scopes_danger = ["public_profile", "repo", "user:email"]
        
        self.assertEqual(len(rule_based_check(scopes_safe)), 0)
        
        danger_flags = rule_based_check(scopes_danger)
        self.assertEqual(len(danger_flags), 2)
        self.assertIn("repo", danger_flags)

if __name__ == '__main__':
    unittest.main()
