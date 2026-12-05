import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


CHECKER = Path(__file__).with_name("check-skills.sh")
REPOSITORY = CHECKER.parent.parent


SKILL = (
    "---\nname: first-skill\ndisable-model-invocation: true\n"
    "description: A skill.\n---\n"
)


def write_skill(root, text=SKILL, generated=True, name="first-skill"):
    """Write a skill's source and, unless told not to, its generated copy."""
    paths = [f"src/{name}"] + ([f"plugin/skills/{name}"] if generated else [])
    for path in paths:
        skill = root / path / "SKILL.md"
        skill.parent.mkdir(parents=True, exist_ok=True)
        skill.write_text(text)
    return root / "src" / name / "SKILL.md"


def check(root, *dependency_roots):
    return subprocess.run(
        [str(CHECKER), str(root), *map(str, dependency_roots)],
        capture_output=True,
        text=True,
    )


def failed_lines(result, doc="README.md"):
    """Return the line numbers of doc that the checker reported."""
    prefix = doc + ":"
    return {
        int(line[len(prefix):].split(":")[0])
        for line in result.stderr.splitlines()
        if line.startswith(prefix)
    }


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
            write_skill(root, SKILL.replace("first-skill", "solo"), name="solo")
            good = [
                "[`first-skill`](plugin/skills/first-skill/SKILL.md) and [`solo`](plugin/skills/solo/SKILL.md)",
                "[a](./plugin/skills/first-skill/SKILL.md#section \"Title\")",
                "[`first-skill`][ok]",
                "[ok]: <plugin/skills/first-skill/SKILL.md>",
            ]
            bad = [
                "[`first-skill`](first-skill/SKILL.md)",
                "[a](<first-skill/SKILL.md>)",
                "[a]( first-skill/SKILL.md)",
                "[a](./first-skill/SKILL.md \"Title\")",
                "[`first-skill`](first-skill/)",
                "[`first-skill`](https://example.com)",
                "[`first-skill`](plugin/skills/first-skil/SKILL.md)",
                "[`first-skill`][missing]",
                "[a][spaced] and [b][tight]",
                '<a href="first-skill/SKILL.md">first</a>',
                "[a](https://example.com/o/r/blob/" + "0" * 40 + "/plugin/skills/first-skill/SKILL.md)",
                "[s](solo/SKILL.md)",
            ]
            definitions = "[spaced]:   first-skill/SKILL.md\n[tight]:first-skill/SKILL.md\n"
            (root / "README.md").write_text("\n\n".join(good + bad) + "\n\n" + definitions)
            result = check(root)
            self.assertNotEqual(result.returncode, 0)
            first_bad = 2 * len(good) + 1
            self.assertEqual(
                failed_lines(result),
                set(range(first_bad, first_bad + 2 * len(bad), 2)),
                result.stderr,
            )
            self.assertIn(
                "links skill `first-skill` to first-skill/SKILL.md; "
                "link plugin/skills/first-skill/SKILL.md",
                result.stderr,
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

    def test_documentation_links_dependency_skill_by_url(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "extension"
            dependency = Path(directory) / "jstack"
            write_skill(root)
            write_skill(dependency, SKILL.replace("first-skill", "dep-skill"), name="dep-skill")
            commit = "0123456789abcdef0123456789abcdef01234567"
            base = "https://example.com/o/jstack/blob/"
            good = (
                f"[`dep-skill`]({base}{commit}/plugin/skills/dep-skill/SKILL.md) and "
                f"[`dep-skill`]({base}main/plugin/skills/dep-skill/SKILL.md)"
            )
            bad = [
                "[`dep-skill`](dep-skill/SKILL.md)",
                "[`dep-skill`](plugin/skills/dep-skill/SKILL.md)",
                "[`dep-skill`](../jstack/plugin/skills/dep-skill/SKILL.md)",
                f"[`dep-skill`]({base}main/plugin/skills/dep-skill/)",
                f"[a]({base}{commit}/dep-skill/SKILL.md)",
            ]
            readme = root / "README.md"
            readme.write_text(
                "[`first-skill`](plugin/skills/first-skill/SKILL.md) builds on "
                + good + ".\n"
            )
            result = check(root, dependency)
            self.assertEqual(result.returncode, 0, result.stderr)
            readme.write_text(readme.read_text() + "".join(f"\n{link}\n" for link in bad))
            result = check(root, dependency)
            self.assertEqual(failed_lines(result), {3, 5, 7, 9, 11}, result.stderr)
            self.assertIn(
                "link a URL to its plugin/skills/dep-skill/SKILL.md in its own repository",
                result.stderr,
            )

    def test_code_names_skill_instead_of_path(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            readme = root / "README.md"
            readme.write_text(
                "Run [`first-skill`](plugin/skills/first-skill/SKILL.md), "
                "or write `<!-- include:first-skill -->`.\n\n"
                "```md\nSee first-skill and [a](https://example.com).\n```\n"
            )
            result = check(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            readme.write_text(
                readme.read_text()
                + "\nUse `[a](plugin/skills/first-skill/SKILL.md)`.\n\n"
                "```md\n[a](first-skill/SKILL.md)\n```\n\n"
                "Edit `first-skill/SKILL.md`.\n\n"
                "Code `[a](first-skill/)` here.\n\n"
                "Code `see first-skill/references/x.md` here.\n\n"
                "Code `plugin\\skills\\first-skill\\SKILL.md` here.\n"
            )
            result = check(root)
            self.assertEqual(failed_lines(result), {7, 10, 13, 15, 17, 19}, result.stderr)
            self.assertIn(
                "shows skill `first-skill` by its path in code; write its name",
                result.stderr,
            )

    def test_every_link_text_meets_every_destination(self):
        # Each kind of link text is paired with each kind of destination, so a
        # rule that inspects only the text or only the path cannot let a bad
        # pair through unnoticed. Passing pairs are listed by hand.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            write_skill(root, SKILL.replace("first-skill", "second-skill"), name="second-skill")
            texts = {
                "plain": "docs",
                "labeled": "`first-skill`",
                "mixed": "the `first-skill` skill",
                "two skills": "`first-skill` and `second-skill`",
            }
            destinations = {
                "built": "plugin/skills/first-skill/SKILL.md",
                "built anchor": "./plugin/skills/first-skill/SKILL.md#intent",
                "source": "src/first-skill/SKILL.md",
                "source directory": "src/first-skill/",
                "built directory": "plugin/skills/first-skill/",
                "other skill": "plugin/skills/second-skill/SKILL.md",
                "built typo": "plugin/skills/first-skil/SKILL.md",
                "source typo": "src/first-skil/SKILL.md",
                "unrelated URL": "https://example.com/docs",
                "own skill URL": "https://example.com/o/r/blob/" + "0" * 40
                + "/plugin/skills/first-skill/SKILL.md",
                "unrelated file": "CONTRIBUTING.md",
            }
            passing = {
                ("plain", "built"),
                ("plain", "built anchor"),
                ("plain", "other skill"),
                ("plain", "unrelated URL"),
                ("plain", "unrelated file"),
                ("labeled", "built"),
                ("labeled", "built anchor"),
                ("mixed", "built"),
                ("mixed", "built anchor"),
            }
            lines = [
                "[`first-skill`](plugin/skills/first-skill/SKILL.md) "
                "[`second-skill`](plugin/skills/second-skill/SKILL.md)"
            ]
            expected = set()
            for text_kind, text in texts.items():
                for destination_kind, destination in destinations.items():
                    lines.append(f"[{text}]({destination})")
                    if (text_kind, destination_kind) not in passing:
                        expected.add(2 * len(lines) - 1)
            (root / "README.md").write_text("\n\n".join(lines) + "\n")
            result = check(root)
            self.assertEqual(failed_lines(result), expected, result.stderr)
            self.assertIn(
                "links plugin/skills/first-skil/SKILL.md, but there is no skill `first-skil`",
                result.stderr,
            )

    def test_readme_must_link_every_skill_outside_code(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            (root / "README.md").write_text("```\n`first-skill`\n```\n")
            (root / "CONTRIBUTING.md").write_text(
                "See [`first-skill`](plugin/skills/first-skill/SKILL.md).\n"
            )
            result = check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("README.md: does not link skill `first-skill`", result.stderr)
            (root / "README.md").write_text(
                "See [the skill](plugin/skills/first-skill/SKILL.md).\n"
            )
            result = check(root)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_line_numbers_count_breaks_inside_code_and_html(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            (root / "README.md").write_text(
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)\n\n"
                "a `x\ny`\nb\n[a](first-skill/SKILL.md)\n\n"
                "a <span\nclass=x>\nb\n[a](first-skill/SKILL.md)\n\n"
                "<a href=first-skill/SKILL.md>unquoted</a>\n"
            )
            result = check(root)
            self.assertEqual(failed_lines(result), {6, 11, 13}, result.stderr)

    def test_runs_through_a_symlink(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            write_skill(root)
            (root / "README.md").write_text(
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)\n"
            )
            link = Path(directory) / "check-skills.sh"
            link.symlink_to(CHECKER)
            result = subprocess.run(
                [str(link), str(root)], capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_skill_root_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            (root / "README.md").write_text(
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)\n"
            )
            result = check(root, root / "missing")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing: skill root is not a directory", result.stderr)

    def test_skill_root_without_src_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            write_skill(root)
            (root / "README.md").write_text(
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)\n"
            )
            dependency = Path(directory) / "flat"
            (dependency / "dep-skill").mkdir(parents=True)
            (dependency / "dep-skill" / "SKILL.md").write_text(SKILL)
            result = check(root, dependency)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("flat: skill root has no src directory", result.stderr)


def readme_lines(root, lines):
    """Write lines to the README, one paragraph each, and return their line numbers."""
    (root / "README.md").write_text("\n\n".join(lines) + "\n")
    return [2 * index + 1 for index in range(len(lines))]


class CheckerCaseTests(unittest.TestCase):
    """One case for each mistake a mutation of the checker could hide."""

    def test_dependency_link_cases(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "extension"
            dependency = Path(directory) / "jstack"
            write_skill(root)
            for name in ("dep-skill", "other-dep"):
                write_skill(dependency, SKILL.replace("first-skill", name), name=name)
            write_skill(dependency, SKILL.replace("first-skill", "unbuilt-dep"),
                        generated=False, name="unbuilt-dep")
            url = "https://example.com/o/jstack/blob/main/plugin/skills/"
            good = [
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)",
                f"[`dep-skill`]({url}dep-skill/SKILL.md)",
                "[build](https://ci.example/dep-skill)",
            ]
            bad = [
                f"[`dep-skill`]({url}other-dep/SKILL.md)",
                f"[`dep-skill`]({url}dep-skill/SKILL.md/extra)",
                f"[`unbuilt-dep`]({url}unbuilt-dep/SKILL.md)",
                "[`dep-skill`](plugin/skills/first-skill/SKILL.md)",
                "Uses `dep-skill`.",
            ]
            numbers = readme_lines(root, good + bad)
            result = check(root, dependency)
            self.assertEqual(failed_lines(result), set(numbers[len(good):]), result.stderr)
            self.assertIn(
                f"links skill `unbuilt-dep`, but {dependency} has no "
                "plugin/skills/unbuilt-dep/SKILL.md; build that checkout",
                result.stderr,
            )

    def test_own_link_edge_cases(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            good = [
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)",
                "[build](https://ci.example/first-skill)",
                "[site](https://example.com/first-skill/)",
            ]
            bad = [
                '<p><a href="first-skill/SKILL.md">block HTML</a></p>',
                "![image](first-skill/SKILL.md)",
                "[query](first-skill/SKILL.md?plain=1)",
                "[encoded](https://example.com/o/r/blob/main/plugin/skills/first%2Dskill/SKILL.md)",
                "[scheme](x:/../plugin/skills/first-skill/SKILL.md)",
                "[typo folder](plugin/skills/first-skil/)",
                "[backslash](plugin\\skills\\first-skil\\SKILL.md)",
            ]
            numbers = readme_lines(root, good + bad)
            result = check(root)
            self.assertEqual(failed_lines(result), set(numbers[len(good):]), result.stderr)

    def test_code_path_cases(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            good = [
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)",
                "Run `/usr/first-skill/bin/tool`.",
                "Run `make first-skill`.",
            ]
            bad = [
                "Edit `first-skill\\SKILL.md`.",
                "Open `plugin\\skills\\first-skill`.",
                "Run `make -C first-skill/ html`.",
                "Open `./first-skill/references/x.md`.",
            ]
            numbers = readme_lines(root, good + bad)
            fence = "```\nfirst line\nsecond line\nsee first-skill/SKILL.md\n```\n"
            readme = root / "README.md"
            readme.write_text(readme.read_text() + "\n" + fence)
            fence_line = numbers[-1] + 5
            result = check(root)
            self.assertEqual(
                failed_lines(result), set(numbers[len(good):]) | {fence_line}, result.stderr
            )

    def test_line_numbers_in_blockquotes_and_lists(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            (root / "README.md").write_text(
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)\n\n"
                "> a `x\n> y` b\n> c\n> [a](first-skill/SKILL.md)\n\n"
                "- a `x\n  y` b\n  c\n  [a](first-skill/SKILL.md)\n\n"
                "1. a `x\n   y`\n   [a](first-skill/SKILL.md)\n"
            )
            result = check(root)
            self.assertEqual(failed_lines(result), {6, 11, 15}, result.stderr)


class ShellCheckTests(unittest.TestCase):
    """Rules check-skills.sh applies itself, each with a failing case."""

    def broken_skill(self, frontmatter):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root, frontmatter)
            (root / "README.md").write_text(
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)\n"
            )
            return check(root)

    def test_frontmatter_rules(self):
        cases = {
            "frontmatter description is missing":
                "---\nname: first-skill\ndisable-model-invocation: true\n---\n",
            "disable-model-invocation is not true":
                "---\nname: first-skill\ndisable-model-invocation: false\ndescription: A.\n---\n",
            "frontmatter name does not match the directory":
                "---\nname: other-name\ndisable-model-invocation: true\ndescription: A.\n---\n",
        }
        for message, frontmatter in cases.items():
            with self.subTest(message):
                result = self.broken_skill(frontmatter)
                self.assertIn(f"first-skill: {message}", result.stderr)

    def test_skill_count_and_missing_skill_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_skill(root)
            (root / "README.md").write_text(
                "This repository has two skills: "
                "[`first-skill`](plugin/skills/first-skill/SKILL.md).\n"
            )
            (root / "src" / "empty-dir").mkdir()
            result = check(root)
            self.assertIn("says it has two skills, but the repository has 1", result.stderr)
            self.assertIn("empty-dir: missing SKILL.md", result.stderr)

    def test_missing_uv_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            write_skill(root)
            (root / "README.md").write_text(
                "[`first-skill`](plugin/skills/first-skill/SKILL.md)\n"
            )
            tools = Path(directory) / "bin"
            tools.mkdir()
            for tool in ("bash", "awk", "grep", "head", "basename", "dirname", "readlink", "python3"):
                found = shutil.which(tool)
                if found:
                    (tools / tool).symlink_to(found)
            result = subprocess.run(
                [str(tools / "bash"), str(CHECKER), str(root)],
                capture_output=True, text=True, env={"PATH": str(tools)},
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("uv is required to check documentation links", result.stderr)

    def test_stale_generated_skill_fails_even_through_a_symlink(self):
        with tempfile.TemporaryDirectory() as directory:
            copy = Path(directory) / "jstack"
            shutil.copytree(
                REPOSITORY, copy, ignore=shutil.ignore_patterns(".git", "__pycache__")
            )
            generated = copy / "plugin" / "skills" / "review-change" / "SKILL.md"
            generated.write_text(generated.read_text() + "\nEdited by hand.\n")
            link = Path(directory) / "linked"
            link.symlink_to(copy)
            for root in (copy, link):
                with self.subTest(root=root.name):
                    result = subprocess.run(
                        [str(copy / "scripts" / "check-skills.sh"), str(root)],
                        capture_output=True, text=True,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("generated skills are stale", result.stderr)


if __name__ == "__main__":
    unittest.main()
