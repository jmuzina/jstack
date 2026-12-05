# Contributing to jstack

This guide covers two kinds of work: extending jstack from a separate
repository, and changing jstack itself.

## Extend jstack

Put organization- or product-specific skills in a separate repository so
jstack stays usable for any project. An extension that depends on shared rules
must include them in its installed skill, rather than loading another skill at
runtime. Its build must use the jstack source as the authority and fail when
generated copies are stale. Keep skill names unique across both repositories.

An extension can use the jstack builder to copy marked rules or an entire
skill into its own generated tree. The builder and the skill check read source
skills from each repository's `src` directory, so an extension keeps its
sources in `src/<skill>/SKILL.md`, as jstack does:

```bash
python3 <path-to-jstack>/scripts/build-skills.py \
  --root <path-to-extension> --dependency-root <path-to-jstack>
python3 <path-to-jstack>/scripts/build-skills.py \
  --root <path-to-extension> --dependency-root <path-to-jstack> --check
```

In an extension's source skill, write an include comment such as
`<!-- include:review-change#evidence-levels -->` to copy a marked section of
[`review-change`](plugin/skills/review-change/SKILL.md), or
`<!-- include:advance-change -->` to copy all of
[`advance-change`](plugin/skills/advance-change/SKILL.md). Section names come
from the `shared` comments in the source skill, such as
`<!-- shared:evidence-levels -->`, which the generated file omits. Install the
generated extension skills alongside the generated jstack skills. Its CI must
provide the intended jstack checkout and run both the builder's check above
and the skill check against it; copying files manually would let the rules
drift. The skill check needs [uv](https://docs.astral.sh/uv/) and takes the
extension first, then the jstack checkout:

```bash
<path-to-jstack>/scripts/check-skills.sh <path-to-extension> <path-to-jstack>
```

An extension's README and CONTRIBUTING.md link a jstack skill by a URL to its
generated file, such as
`https://github.com/<owner>/jstack/blob/main/plugin/skills/<skill>/SKILL.md`,
because the jstack checkout is not part of the extension. The URL may name a
branch or a commit; a branch needs no update when the extension upgrades
jstack, though it can show a newer version than the extension uses. They link
the extension's own skills by relative path, as jstack does.

## Change jstack

[AGENTS.md](AGENTS.md) covers skill naming and the rules for maintaining
jstack. Edit the source skills under `src`, then run
`make build` to regenerate the shared runtime tree under `plugin/skills`. The
`include` and `shared` comments identify rules to copy; do not edit the
generated files directly. The builder fails on missing, duplicate, or cyclic
includes and broken local links.

The README and this guide link each skill's generated file, so readers see
the complete skill an agent runs. A source skill's `include` comments leave
its shared sections empty. In prose, a skill named in backticks is a link to
that file. Code spans and code blocks render links as plain text, so there a
skill is written by its bare name, never by the path to its file.

Run `make test` before committing. It runs `scripts/check-skills.sh`, which
checks generated files, frontmatter, names, invocation settings, README
listings, and documentation links, and the builder's own tests. CI runs the
same target. The link check parses Markdown with a library, so it needs
[uv](https://docs.astral.sh/uv/), which installs the library on first use;
an extension's CI needs uv too.
