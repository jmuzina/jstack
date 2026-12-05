#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown-it-py>=3,<5"]
# ///
"""Check how the README and CONTRIBUTING.md refer to skills.

A source skill's include comments leave its shared sections empty, so readers
must reach the generated copy under plugin/skills. A skill in the repository
being checked is linked by relative path; a skill from a dependency root, such
as the jstack checkout an extension builds on, lives in another repository and
is linked by a URL to its generated file, at a branch or a commit. These links
help readers browse, so a branch that shows a newer version than the one the
extension uses is acceptable, and saves updating links on every upgrade. A skill
named in prose must be linked, and the README must link every skill in the
repository, because it is where readers find them.

A link refers to a skill when a code span in its text names one, or when its
path has the shape of a skill path, such as plugin/skills/<name>/SKILL.md or
<name>/SKILL.md, even if no skill has that name: a typo must fail, not pass
unchecked.

Code spans and code blocks render link syntax as plain text, so nothing there
can be followed. There a skill is written by name rather than by a path to its
file.

Usage: uv run --script check-doc-links.py repository-root [dependency-root...]
"""

import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

DOCS = ("README.md", "CONTRIBUTING.md")
BUILT = "plugin/skills/{}/SKILL.md"
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
UPSTREAM = re.compile(r"/plugin/skills/([^/]+)/SKILL\.md$")
# In code, a path into a skill: plugin/skills/<name>, <name>/SKILL.md, or a
# path that starts with <name>/, with either slash, since code may show
# Windows paths. A name in the middle of a path, as in /usr/<name>/bin, is
# some other folder.
NAME = r"([a-z0-9]+(?:-[a-z0-9]+)*)"
CODE_SKILL_PATH = re.compile(
    r"plugin[/\\]skills[/\\]" + NAME
    + r"|(?<![a-z0-9-])" + NAME + r"[/\\]SKILL\.md"
    + r"""|(?<![^\s"'(\[=<])(?:\.[/\\])?""" + NAME + r"[/\\]"
)
ANCHOR = re.compile(
    r"""<a\s[^>]*?href\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+))""", re.IGNORECASE
)
PARSER = MarkdownIt("commonmark").enable("table")


def skills(root):
    return {
        path.parent.name
        for path in Path(root).glob("*/SKILL.md")
        if path.parent.name not in ("plugin", "scripts")
    }


def references(text):
    """Yield (line, kind, value) for each way the text can refer to a skill.

    kind is "link" with (spans, destination), where spans are the code spans
    in the link's text; "mention" with a code span outside a link; or "code"
    with the text of a code span or block.
    """
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = text.split("\n")
    for block in PARSER.parse(text):
        start = block.map[0] + 1 if block.map else 1
        if block.type in ("fence", "code_block"):
            yield start + (block.type == "fence"), "code", block.content
        elif block.type == "html_block":
            yield from html_links(start, block.content)
        elif block.type == "inline":
            source = "\n".join(lines[block.map[0]:block.map[1]]) if block.map else ""
            yield from inline_references(start, block.children or [], source)


def html_links(line, html):
    for match in ANCHOR.finditer(html):
        destination = next(group for group in match.groups() if group is not None)
        yield line + html.count("\n", 0, match.start()), "link", ((), destination)


def code_span_source(token, source, cursor):
    """Find a code span token in its block's source, from cursor onward.

    The parser turns line breaks inside a code span into spaces, so the span's
    own line breaks are only visible in the source. Return the match or None.
    """
    # A line break in the source may be followed by the prefix of a blockquote
    # or the indent of a list item, which the parser removed.
    space = "(?: |\n[ \t>]*)"
    content = "".join(space if char == " " else re.escape(char) for char in token.content)
    fence = re.escape(token.markup)
    return re.compile(fence + space + "?" + content + space + "?" + fence).search(source, cursor)


def inline_references(line, children, source):
    """Yield references from an inline block that starts on the given line.

    Lines are counted from line breaks between tokens and inside code spans
    and inline HTML, which the parser does not report as separate tokens.
    """
    link = None
    cursor = 0
    for token in children:
        if token.type in ("softbreak", "hardbreak"):
            line += 1
        elif token.type == "link_open":
            link = {"line": line, "href": token.attrGet("href"), "spans": []}
        elif token.type == "link_close" and link:
            yield link["line"], "link", (tuple(link["spans"]), link["href"])
            link = None
        elif token.type == "image":
            yield line, "link", ((), token.attrGet("src"))
        elif token.type == "html_inline":
            yield from html_links(line, token.content)
            line += token.content.count("\n")
        elif token.type == "code_inline":
            if link is not None:
                link["spans"].append(token.content)
            else:
                yield line, "mention", token.content
            yield line, "code", token.content
            match = code_span_source(token, source, cursor)
            if match:
                line += match.group().count("\n")
                cursor = match.end()


def target_path(destination):
    """Return (is_url, path) for a link destination, without anchor or query.

    Backslashes count as slashes, so a Windows-style path is checked too.
    """
    if SCHEME.match(destination):
        return True, unquote(urlsplit(destination).path).replace("\\", "/")
    target = unquote(destination.split("#")[0].split("?")[0]).replace("\\", "/")
    return False, posixpath.normpath(target) if target else "."


def skill_shaped(path, is_url, known):
    """Return the skill name a path has the shape of, known or not.

    plugin/skills/<name>/... and <name>/SKILL.md are skill-shaped, and so is a
    relative link to a known skill's directory. A URL whose last segment merely
    equals a skill name, such as a badge or site link, is not. A URL can point
    at another project's skills, so there only known names count.
    """
    parts = [part for part in path.split("/") if part not in ("", ".")]
    name = None
    for index in range(len(parts) - 2):
        if parts[index:index + 2] == ["plugin", "skills"]:
            name = parts[index + 2]
    if name is None and len(parts) >= 2 and parts[-1] == "SKILL.md":
        name = parts[-2]
    if name is None and not is_url and parts and parts[-1] in known:
        name = parts[-1]
    if is_url and name not in known:
        return None
    return name


def check_link(root, spans, destination, own, dependencies):
    """Return the problem with one link, or None.

    dependencies maps each dependency skill's name to the root that holds it.
    """
    known = own | set(dependencies)
    is_url, path = target_path(destination)
    labels = sorted({span for span in spans if span in known})
    if len(labels) > 1:
        return f"link text names several skills ({', '.join(labels)}); link each separately"
    name = labels[0] if labels else skill_shaped(path, is_url, known)
    if name is None:
        return None
    if name not in known:
        return f"links {destination}, but there is no skill `{name}`"
    if name in own:
        expected = BUILT.format(name)
        if is_url or path != expected:
            return f"links skill `{name}` to {destination}; link {expected}"
        if not (root / expected).is_file():
            return f"links {expected}, which does not exist; run the build"
        return None
    upstream = UPSTREAM.search(path) if is_url else None
    if not upstream or upstream.group(1) != name:
        return (
            f"links skill `{name}` to {destination}; link a URL to its "
            f"{BUILT.format(name)} in its own repository"
        )
    if not (dependencies[name] / BUILT.format(name)).is_file():
        return (
            f"links skill `{name}`, but {dependencies[name]} has no "
            f"{BUILT.format(name)}; build that checkout or use one whose skills are built"
        )
    return None


def check(root, dependency_roots):
    root = Path(root)
    own = skills(root)
    dependencies = {}
    for dependency_root in dependency_roots:
        for name in skills(dependency_root):
            if name not in own:
                dependencies.setdefault(name, Path(dependency_root))
    known = own | set(dependencies)
    problems = []
    listed = set()
    for doc in DOCS:
        path = root / doc
        if not path.is_file():
            continue
        for line, kind, value in references(path.read_text(encoding="utf-8")):
            if kind == "link":
                spans, destination = value
                problem = check_link(root, spans, destination, own, dependencies)
                if problem:
                    problems.append((doc, line, problem))
                if doc == "README.md":
                    listed.update(span for span in spans if span in own)
                    listed.add(skill_shaped(target_path(destination)[1], False, own))
            elif kind == "mention" and value in known:
                problems.append((doc, line, f"mentions skill `{value}` without linking to it"))
            elif kind == "code":
                for match in CODE_SKILL_PATH.finditer(value):
                    name = next(group for group in match.groups() if group)
                    if name in known:
                        problems.append((
                            doc,
                            line + value.count("\n", 0, match.start()),
                            f"shows skill `{name}` by its path in code; write its name, `{name}`",
                        ))
    for name in sorted(own - listed):
        problems.append(("README.md", 0, f"does not link skill `{name}`"))
    return sorted(set(problems))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    problems = check(sys.argv[1], [Path(d) for d in sys.argv[2:]])
    for doc, line, message in problems:
        location = f"{doc}:{line}" if line else doc
        print(f"{location}: {message}", file=sys.stderr)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
