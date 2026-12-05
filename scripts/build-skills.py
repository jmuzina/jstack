#!/usr/bin/env python3
"""Build self-contained skills from the repository's skill sources."""

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "plugin" / "skills"
INCLUDE = re.compile(
    r"^<!-- include:([a-z0-9]+(?:-[a-z0-9]+)*)(?:#([a-z0-9-]+))? -->$",
    re.MULTILINE,
)
MARKER = re.compile(
    r"^<!-- (shared|endshared):([a-z0-9-]+) -->$", re.MULTILINE
)
HEADING = re.compile(r"^(#{1,6})(\s.*)$")
LINK = re.compile(r"!?\[[^\]]+\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


class BuildError(Exception):
    pass


def sources(root):
    return {
        path.parent.name: path
        for path in sorted(root.glob("*/SKILL.md"))
        if path.parent.name != "plugin"
    }


def read_source(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise BuildError(f"{path}: missing frontmatter")
    return text


def fragment(text, name, path):
    begin = f"<!-- shared:{name} -->"
    end = f"<!-- endshared:{name} -->"
    if text.count(begin) != 1 or text.count(end) != 1:
        raise BuildError(f"{path}: expected one matching pair for {name}")
    start = text.index(begin) + len(begin)
    finish = text.index(end)
    if finish < start:
        raise BuildError(f"{path}: reversed markers for {name}")
    return text[start:finish].strip()


def headings(text):
    """Yield (index, level) for each Markdown heading line outside code fences."""
    fence = None
    for index, line in enumerate(text.split("\n")):
        match = FENCE.match(line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        heading = HEADING.match(line) if fence is None else None
        if heading:
            yield index, len(heading.group(1))


def nest(content, parent_level):
    """Shift included headings so the highest sits one level below the parent.

    Without this, an included skill's sections would sit beside the including
    skill's own sections, so a reader could not tell, for example, which Report
    section belongs to which workflow.
    """
    found = list(headings(content))
    if not found:
        return content
    shift = parent_level + 1 - min(level for _, level in found)
    if shift <= 0:
        return content
    lines = content.split("\n")
    for index, level in found:
        if level + shift > 6:
            raise BuildError(f"included heading nests deeper than level 6: {lines[index]}")
        lines[index] = "#" * shift + lines[index]
    return "\n".join(lines)


def validate_markers(text, path):
    active = None
    seen = set()
    for match in MARKER.finditer(text):
        kind, name = match.groups()
        if kind == "shared":
            if active or name in seen:
                raise BuildError(f"{path}: nested or duplicate marker {name}")
            active = name
            seen.add(name)
        elif active != name:
            raise BuildError(f"{path}: unmatched end marker {name}")
        else:
            active = None
    if active:
        raise BuildError(f"{path}: missing end marker {active}")


def build(root=None, dependency_roots=()):
    root = root or ROOT
    own_paths = sources(root)
    if not own_paths:
        raise BuildError(f"{root}: no skill sources found")
    paths = own_paths.copy()
    for dependency_root in dependency_roots:
        dependency_paths = sources(dependency_root)
        if not dependency_paths:
            raise BuildError(f"{dependency_root}: no dependency skills found")
        collisions = paths.keys() & dependency_paths.keys()
        if collisions:
            raise BuildError("duplicate skill names: " + ", ".join(sorted(collisions)))
        paths.update(dependency_paths)
    texts = {name: read_source(path) for name, path in paths.items()}
    for name, text in texts.items():
        validate_markers(text, paths[name])

    def expand(text, stack):
        def substitute(match):
            name, section = match.groups()
            key = (name, section)
            if name not in texts:
                raise BuildError(f"unknown skill in include: {name}")
            if key in stack:
                raise BuildError(f"cyclic skill include: {name}#{section or '*'}")
            source = texts[name]
            if section:
                content = fragment(source, section, paths[name])
            else:
                body = source.split("\n---\n", 1)[1].lstrip()
                content = re.sub(r"^# .*\n+", "", body, count=1).strip()
            before = text[: match.start()]
            parent = [level for _, level in headings(before)]
            return nest(expand(content, stack + (key,)), parent[-1] if parent else 0)

        text = INCLUDE.sub(substitute, text)
        return MARKER.sub("", text)

    result = {}
    for name, path in own_paths.items():
        rendered = expand(texts[name], ((name, None),))
        if "<!-- include:" in rendered or "<!-- shared:" in rendered or "<!-- endshared:" in rendered:
            raise BuildError(f"{path}: invalid or unresolved directive")
        result[Path(name) / "SKILL.md"] = rendered.encode("utf-8")
        for asset in path.parent.rglob("*"):
            if asset.is_symlink():
                raise BuildError(f"{asset}: symlinked assets are not supported")
            if asset.is_file() and asset != path:
                result[Path(name) / asset.relative_to(path.parent)] = asset.read_bytes()
    return result


def markdown_prose(text):
    fence = None
    for line in text.splitlines():
        match = FENCE.match(line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is None:
            yield re.sub(r"`+[^`\n]*`+", "", line)


def check_links(files, output=None):
    output = output or OUTPUT
    for path, data in files.items():
        if path.suffix.lower() != ".md":
            continue
        for line in markdown_prose(data.decode("utf-8")):
            for match in LINK.finditer(line):
                target = urlsplit(match.group(1))
                if target.scheme or target.netloc or not target.path:
                    continue
                destination = (output / path.parent / unquote(target.path)).resolve()
                if not destination.is_relative_to(output.resolve()):
                    raise BuildError(f"{path}: link leaves the generated skills tree: {match.group(1)}")
                relative = destination.relative_to(output.resolve())
                if relative not in files and not any(relative in p.parents for p in files):
                    raise BuildError(f"{path}: broken link: {match.group(1)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated skills are stale")
    parser.add_argument("--root", type=Path, default=ROOT, help="repository containing the skill sources")
    parser.add_argument(
        "--dependency-root", type=Path, action="append", default=[],
        help="repository containing shared skill sources; may be supplied more than once",
    )
    parser.add_argument("--output", type=Path, help="generated skills directory (default: ROOT/plugin/skills)")
    args = parser.parse_args()
    output = args.output or args.root / "plugin" / "skills"
    files = build(args.root, args.dependency_root)
    check_links(files, output)
    existing = {p.relative_to(output) for p in output.rglob("*") if p.is_file()}
    unexpected = existing - files.keys()
    if unexpected:
        raise BuildError("unexpected generated files: " + ", ".join(map(str, sorted(unexpected))))
    stale = []
    for path, data in files.items():
        destination = output / path
        if not destination.is_file() or destination.read_bytes() != data:
            if args.check:
                stale.append(str(path))
            else:
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(data)
    if stale:
        raise BuildError("generated skills are stale: " + ", ".join(stale))
    print("Generated skills are current." if args.check else "Generated skills.")


if __name__ == "__main__":
    try:
        main()
    except (BuildError, OSError, UnicodeError) as error:
        print(f"build-skills: {error}", file=sys.stderr)
        sys.exit(1)
