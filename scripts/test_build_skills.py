import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    "build_skills", Path(__file__).with_name("build-skills.py")
)
build_skills = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_skills)


class BuildSkillsTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.output = self.root / "plugin" / "skills"
        self.root_patch = patch.object(build_skills, "ROOT", self.root)
        self.output_patch = patch.object(build_skills, "OUTPUT", self.output)
        self.root_patch.start()
        self.output_patch.start()
        self.addCleanup(self.root_patch.stop)
        self.addCleanup(self.output_patch.stop)

    def skill(self, name, body):
        path = self.root / "src" / name / "SKILL.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f"---\nname: {name}\n---\n\n# {name}\n\n{body}\n",
            encoding="utf-8",
        )
        return path

    def run_builder(self, *args):
        with patch.object(sys, "argv", ["build-skills.py", *args]):
            with contextlib.redirect_stdout(io.StringIO()):
                build_skills.main()

    def test_expands_shared_rules_and_detects_stale_output(self):
        source = self.skill(
            "base-skill",
            "<!-- shared:evidence -->\nProven by a run.\n<!-- endshared:evidence -->",
        )
        self.skill("other-skill", "<!-- include:base-skill#evidence -->")
        self.run_builder()
        result = (self.output / "other-skill" / "SKILL.md").read_text()
        self.assertIn("Proven by a run.", result)
        self.assertNotIn("<!-- include:", result)
        self.run_builder("--check")
        source.write_text(source.read_text().replace("a run", "an actual run"))
        with self.assertRaisesRegex(build_skills.BuildError, "stale"):
            self.run_builder("--check")

    def test_nests_included_headings_under_the_include_heading(self):
        self.skill("base-skill", "## Report\n\nBase report.\n\n### Detail\n\nMore.")
        self.skill("other-skill", "## Report\n\nOwn report.\n\n## Shared\n\n<!-- include:base-skill -->")
        self.run_builder()
        result = (self.output / "other-skill" / "SKILL.md").read_text()
        self.assertIn("## Report\n\nOwn report.", result)
        self.assertIn("### Report\n\nBase report.", result)
        self.assertIn("#### Detail", result)
        self.assertEqual(result.count("\n## Report\n"), 1)

    def test_rejects_missing_and_cyclic_includes(self):
        self.skill("first-skill", "<!-- include:missing-skill -->")
        with self.assertRaisesRegex(build_skills.BuildError, "unknown skill"):
            build_skills.build()
        self.skill("first-skill", "<!-- include:second-skill -->")
        self.skill("second-skill", "<!-- include:first-skill -->")
        with self.assertRaisesRegex(build_skills.BuildError, "cyclic"):
            build_skills.build()

    def test_whole_skill_include_omits_title_and_frontmatter(self):
        self.skill("base-skill", "Shared workflow.")
        self.skill("other-skill", "<!-- include:base-skill -->")
        rendered = build_skills.build()[Path("other-skill/SKILL.md")].decode()
        self.assertIn("Shared workflow.", rendered)
        self.assertNotIn("# base-skill", rendered)
        self.assertNotIn("name: base-skill", rendered)

    def test_rejects_malformed_and_duplicate_markers(self):
        self.skill("first-skill", "<!-- shared:test -->\nmissing end")
        with self.assertRaisesRegex(build_skills.BuildError, "missing end"):
            build_skills.build()
        self.skill(
            "first-skill",
            "<!-- shared:test -->\na\n<!-- endshared:test -->\n"
            "<!-- shared:test -->\nb\n<!-- endshared:test -->",
        )
        with self.assertRaisesRegex(build_skills.BuildError, "duplicate"):
            build_skills.build()

    def test_checks_links_and_copies_supporting_assets(self):
        skill = self.skill("first-skill", "[guide](guide.md)")
        (skill.parent / "guide.md").write_text("Guide\n", encoding="utf-8")
        self.run_builder()
        self.assertEqual((self.output / "first-skill" / "guide.md").read_text(), "Guide\n")
        skill.write_text(skill.read_text().replace("guide.md", "missing.md"))
        with self.assertRaisesRegex(build_skills.BuildError, "broken link"):
            self.run_builder()
        skill.write_text(skill.read_text().replace("missing.md", "../../outside.md"))
        with self.assertRaisesRegex(build_skills.BuildError, "leaves"):
            self.run_builder()

    def test_refuses_unexpected_generated_file(self):
        self.skill("first-skill", "Hello.")
        self.run_builder()
        (self.output / "first-skill" / "orphan.md").write_text("old")
        with self.assertRaisesRegex(build_skills.BuildError, "unexpected generated"):
            self.run_builder("--check")

    def test_ignores_example_links_in_code(self):
        self.skill(
            "first-skill",
            "```markdown\n[example](missing.md)\n```\n"
            "`[inline](missing.md)`\n"
            "~~~markdown\n![image](missing.png)\n~~~",
        )
        self.run_builder()

    def test_expands_external_rules_and_rejects_colliding_skill_names(self):
        dependency = self.root / "dependency"
        dependency.mkdir()
        base = dependency / "src" / "base-skill" / "SKILL.md"
        base.parent.mkdir(parents=True)
        base.write_text(
            "---\nname: base-skill\n---\n\n# Base\n\n"
            "<!-- shared:evidence -->\nProven by a run.\n<!-- endshared:evidence -->\n"
        )
        self.skill("other-skill", "<!-- include:base-skill#evidence -->")
        self.run_builder("--dependency-root", str(dependency))
        self.assertIn(
            "Proven by a run.",
            (self.output / "other-skill" / "SKILL.md").read_text(),
        )
        self.assertFalse((self.output / "base-skill").exists())
        self.skill("base-skill", "duplicate")
        with self.assertRaisesRegex(build_skills.BuildError, "duplicate skill names"):
            self.run_builder("--dependency-root", str(dependency))


if __name__ == "__main__":
    unittest.main()
