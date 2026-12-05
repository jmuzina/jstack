import subprocess
import tempfile
import unittest
from pathlib import Path


CHECKER = Path(__file__).with_name("check-skills.sh")


SKILL = (
    "---\nname: first-skill\ndisable-model-invocation: true\n"
    "description: A skill.\n---\n"
)


def write_skill(root, text=SKILL, generated=True):
    """Write first-skill's source and, unless told not to, its generated copy."""
    paths = ["first-skill"] + (["plugin/skills/first-skill"] if generated else [])
    for path in paths:
        skill = root / path / "SKILL.md"
        skill.parent.mkdir(parents=True, exist_ok=True)
        skill.write_text(text)
    return root / "first-skill" / "SKILL.md"


def check(root):
    return subprocess.run([str(CHECKER), str(root)], capture_output=True, text=True)


class CheckSkillsTests(unittest.TestCase):
    def test_multiline_description_and_branch_are_not_missing_skills(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "Skills: [`first-skill`](plugin/skills/first-skill/SKILL.md).\n"
            )
            skill = write_skill(
                root,
                "---\nname: first-skill\ndisable-model-invocation: true\n"
                "description:\n  A multiline\n  description.\n---\n"
                "Read the `feature-spec-artifacts`\nbranch for context.\n",
            )
            result = check(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            skill.write_text(
                skill.read_text()
                + "Follow `missing-skill` on the `other-branch`\nbranch.\n"
            )
            result = check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unknown skill `missing-skill`", result.stderr)

    def test_documentation_must_link_skill_mentions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "Use [`first-skill`](plugin/skills/first-skill/SKILL.md) or\n"
                "[`first-skill`][first].\n\n"
                "[first]: plugin/skills/first-skill/SKILL.md\n"
            )
            write_skill(root, SKILL + "See `first-skill`.\n")
            result = check(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            (root / "CONTRIBUTING.md").write_text(
                "Change [`first-skill`](plugin/skills/first-skill/SKILL.md), "
                "not `first-skill`.\n"
            )
            result = check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(
                "CONTRIBUTING.md:1: mentions skill `first-skill` without linking",
                result.stderr,
            )

    def test_documentation_must_link_generated_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            (root / "README.md").write_text(
                "Use [`first-skill`](first-skill/SKILL.md) or\n"
                "[`first-skill`][first].\n\n[first]: ./first-skill/SKILL.md\n"
            )
            (root / "CONTRIBUTING.md").write_text(
                "See [`first-skill`](first-skill/SKILL.md).\n"
            )
            result = check(root)
            self.assertNotEqual(result.returncode, 0)
            for location in ("README.md:1", "README.md:4", "CONTRIBUTING.md:1"):
                self.assertIn(
                    f"{location}: links source skill `first-skill`", result.stderr
                )

    def test_documentation_link_fails_when_skills_are_not_built(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root, generated=False)
            (root / "README.md").write_text(
                "Use [`first-skill`](plugin/skills/first-skill/SKILL.md).\n"
            )
            result = check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(
                "README.md:1: links plugin/skills/first-skill/SKILL.md, "
                "which does not exist; run the build",
                result.stderr,
            )


if __name__ == "__main__":
    unittest.main()
