import subprocess
import tempfile
import unittest
from pathlib import Path


CHECKER = Path(__file__).with_name("check-skills.sh")


class CheckSkillsTests(unittest.TestCase):
    def test_multiline_description_and_branch_are_not_missing_skills(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "Skills: [`first-skill`](first-skill/SKILL.md).\n"
            )
            skill = root / "first-skill" / "SKILL.md"
            skill.parent.mkdir()
            skill.write_text(
                "---\nname: first-skill\ndisable-model-invocation: true\n"
                "description:\n  A multiline\n  description.\n---\n"
                "Read the `feature-spec-artifacts`\nbranch for context.\n"
            )
            result = subprocess.run(
                [str(CHECKER), str(root)], capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            skill.write_text(
                skill.read_text()
                + "Follow `missing-skill` on the `other-branch`\nbranch.\n"
            )
            result = subprocess.run(
                [str(CHECKER), str(root)], capture_output=True, text=True
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unknown skill `missing-skill`", result.stderr)

    def test_documentation_must_link_skill_mentions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            readme = root / "README.md"
            readme.write_text(
                "Use [`first-skill`](first-skill/SKILL.md) or\n"
                "[`first-skill`][first].\n\n[first]: first-skill/SKILL.md\n"
            )
            skill = root / "first-skill" / "SKILL.md"
            skill.parent.mkdir()
            skill.write_text(
                "---\nname: first-skill\ndisable-model-invocation: true\n"
                "description: A skill.\n---\nSee `first-skill`.\n"
            )
            result = subprocess.run(
                [str(CHECKER), str(root)], capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            (root / "CONTRIBUTING.md").write_text(
                "Change [`first-skill`](first-skill/SKILL.md), not `first-skill`.\n"
            )
            result = subprocess.run(
                [str(CHECKER), str(root)], capture_output=True, text=True
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(
                "CONTRIBUTING.md:1: mentions skill `first-skill` without linking",
                result.stderr,
            )


if __name__ == "__main__":
    unittest.main()
