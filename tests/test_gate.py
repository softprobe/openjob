"""The merge workflow relies on the trusted checker for the selected head."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class WorkflowWiringTests(unittest.TestCase):
    def test_squash_merge_requires_trusted_validation(self) -> None:
        text = (ROOT / ".github/workflows/automerge.yml").read_text(encoding="utf-8")
        self.assertIn("needs: trusted-validate", text)
        self.assertIn("needs.trusted-validate.result == 'success'", text)
        self.assertIn("needs.trusted-validate.outputs.automerge == 'true'", text)
        self.assertIn('"$head_parent" != "$HEAD_SHA"', text)
        self.assertIn('"$base_parent" != "$BASE_SHA"', text)
        self.assertIn('merge_method: "squash"', text)
        self.assertIn('                sha,', text)
        self.assertNotIn('check_name: "validate"', text)
