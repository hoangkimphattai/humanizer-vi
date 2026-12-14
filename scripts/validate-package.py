#!/usr/bin/env python3
"""Check Humanizer VI package files without external dependencies."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
REFERENCE_FILES = (
    "patterns-full.md",
    "vietnamese-lexicon.md",
    "vietnamese-registers.md",
    "vietnamese-administrative.md",
)


def read_package_file(path: Path) -> str:
    try:
        raw = path.read_bytes()
    except OSError as error:
        raise SystemExit(f"Cannot read {path.relative_to(ROOT)}: {error}")
    if b"\r\n" in raw:
        raise SystemExit(f"Use LF line endings in {path.relative_to(ROOT)}")
    return raw.decode("utf-8")


def read_plugin(directory: str) -> dict:
    path = ROOT / directory / "plugin.json"
    try:
        return json.loads(read_package_file(path))
    except json.JSONDecodeError as error:
        raise SystemExit(f"Fix the JSON in {path.relative_to(ROOT)}: {error}")


def require_match(match: re.Match[str] | None, message: str) -> re.Match[str]:
    if match is None:
        raise SystemExit(message)
    return match


def numbered_patterns(matches: list[tuple[str, str]], where: str) -> dict[int, str]:
    numbers = [int(number) for number, _ in matches]
    repeated = sorted({number for number in numbers if numbers.count(number) > 1})
    if repeated:
        raise SystemExit(f"Use each pattern number once in {where}: {repeated}")
    return {int(number): name for number, name in matches}


def check_prose_dashes_and_links(path: Path, text: str) -> None:
    in_fence = False
    dash_lines: list[int] = []
    for index, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or line.lstrip().startswith(">"):
            continue
        stripped = re.sub(r"`[^`]*`", "", line)
        if "—" in stripped or "–" in stripped:
            dash_lines.append(index)
    if dash_lines:
        raise SystemExit(
            f"Remove prose em/en-dashes in {path.relative_to(ROOT)} at lines {dash_lines}"
        )

    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
        target = match.group(1)
        if target.startswith(("http://", "https://", "#")):
            continue
        resolved = (path.parent / target.split("#", 1)[0]).resolve()
        if not resolved.exists():
            raise SystemExit(
                f"Broken relative link in {path.relative_to(ROOT)}: {target}"
            )


SKILL_PATH = ROOT / "SKILL.md"
SKILL = read_package_file(SKILL_PATH)
README = read_package_file(ROOT / "README.md")
CHANGELOG = read_package_file(ROOT / "CHANGELOG.md")
PLUGIN = read_plugin(".claude-plugin")
CURSOR_PLUGIN = read_plugin(".cursor-plugin")
CODEX_PLUGIN = read_plugin(".codex-plugin")
PACKAGE_JSON = json.loads(read_package_file(ROOT / "package.json"))

yaml_metadata = require_match(
    re.match(r"\A---\n(.*?)\n---\n", SKILL, re.DOTALL),
    "SKILL.md must begin with YAML metadata",
).group(1)

for unsupported_field in ("version:", "compatibility:", "allowed-tools:"):
    if re.search(rf"(?m)^{re.escape(unsupported_field)}", yaml_metadata):
        raise SystemExit(f"Remove unsupported YAML field: {unsupported_field[:-1]}")

if "version" in PACKAGE_JSON:
    raise SystemExit("Omit version from package.json because pi installs from git")

skill_version = require_match(
    re.search(
        r'(?m)^\s+version:\s*["\']?([0-9]+\.[0-9]+\.[0-9]+(?:-[a-z0-9.-]+)?)["\']?\s*$',
        yaml_metadata,
    ),
    "Add metadata.version to SKILL.md as a SemVer string",
).group(1)
changelog_version = require_match(
    re.search(
        r"(?m)^## ([0-9]+\.[0-9]+\.[0-9]+(?:-[a-z0-9.-]+)?)$",
        CHANGELOG,
    ),
    "Add a version heading to CHANGELOG.md",
).group(1)

package_versions = {
    skill_version,
    changelog_version,
    str(PLUGIN.get("version", "")),
    str(CURSOR_PLUGIN.get("version", "")),
    str(CODEX_PLUGIN.get("version", "")),
}
if len(package_versions) != 1:
    raise SystemExit(
        f"Use one package version in all files: {sorted(package_versions)}"
    )

# Mirror check for root SKILL.md + references/*.md vs skills/humanizer/
cli_dir = ROOT / "skills" / "humanizer"
cli_skill = cli_dir / "SKILL.md"
expected_skills = {SKILL_PATH}
if (ROOT / ".git").exists() or (ROOT / "skills").exists():
    expected_skills.add(cli_skill)
    if (
        not cli_skill.is_file()
        or cli_skill.is_symlink()
        or cli_skill.read_bytes() != SKILL_PATH.read_bytes()
    ):
        raise SystemExit(
            "Refresh the CLI copy: cp SKILL.md skills/humanizer/SKILL.md"
        )
    for filename in REFERENCE_FILES:
        root_ref = ROOT / "references" / filename
        cli_ref = cli_dir / "references" / filename
        if not root_ref.is_file():
            raise SystemExit(f"Missing reference file: references/{filename}")
        if (
            not cli_ref.is_file()
            or cli_ref.is_symlink()
            or cli_ref.read_bytes() != root_ref.read_bytes()
        ):
            raise SystemExit(
                f"Refresh the CLI reference copy: cp references/{filename} skills/humanizer/references/{filename}"
            )

if SKILL_PATH.is_symlink() or set(ROOT.rglob("SKILL.md")) != expected_skills:
    raise SystemExit("Keep only the root SKILL.md and its skills/humanizer copy")
if PLUGIN.get("skills") != ["./"]:
    raise SystemExit("Point the Claude plugin skill loader at the repo root")
if CURSOR_PLUGIN.get("name") != "humanizer":
    raise SystemExit("Set the Cursor plugin name to humanizer")
if "skills" in CURSOR_PLUGIN:
    raise SystemExit("Omit skills from the Cursor plugin so it loads the root SKILL.md")

skill_description = " ".join(
    require_match(
        re.search(r"(?m)^description: \|\n((?:  .*\n)+)", yaml_metadata + "\n"),
        "Write the SKILL.md description as an indented block",
    )
    .group(1)
    .split()
)
MARKETPLACE = json.loads(read_package_file(ROOT / ".claude-plugin" / "marketplace.json"))
package_descriptions = {
    str(PLUGIN.get("description", "")),
    str(CURSOR_PLUGIN.get("description", "")),
    str(CODEX_PLUGIN.get("description", "")),
    str(PACKAGE_JSON.get("description", "")),
    *(str(plugin.get("description", "")) for plugin in MARKETPLACE.get("plugins", [])),
}
if len(package_descriptions) != 1 or not skill_description.startswith(
    next(iter(package_descriptions))
):
    raise SystemExit(
        "Use the first sentence of the SKILL.md description in every plugin manifest: "
        f"{sorted(package_descriptions)}"
    )

# Modular 32-pattern check: §1-§26 in references/patterns-full.md, §27-§32 in SKILL.md
patterns_full_path = ROOT / "references" / "patterns-full.md"
patterns_full = read_package_file(patterns_full_path)
core_patterns = numbered_patterns(
    re.findall(r"(?m)^### ([0-9]+)\. (.+)$", patterns_full),
    "references/patterns-full.md",
)
group_g_patterns = numbered_patterns(
    re.findall(r"(?m)^### ([0-9]+)\. (.+)$", SKILL),
    "SKILL.md",
)

if sorted(core_patterns) != list(range(1, 27)):
    raise SystemExit(f"Expect patterns 1..26 in references/patterns-full.md: {sorted(core_patterns)}")
if sorted(group_g_patterns) != list(range(27, 33)):
    raise SystemExit(f"Expect patterns 27..32 in SKILL.md: {sorted(group_g_patterns)}")

pattern_count = len(core_patterns) + len(group_g_patterns)

pattern_section_match = require_match(
    re.search(
        rf"(?ms)^## Đủ {pattern_count} dấu hiệu AI.*?(?=^## |\Z)",
        README,
    ),
    f"Add '## Đủ {pattern_count} dấu hiệu AI' section to README.md",
)
readme_patterns = numbered_patterns(
    re.findall(r"(?m)^\| ([0-9]+) \| \*\*(.+?)\*\*", pattern_section_match.group(0)),
    "the README pattern table",
)
if sorted(readme_patterns) != list(range(1, pattern_count + 1)):
    raise SystemExit(
        f"List patterns 1 through {pattern_count} once each in README.md: {sorted(readme_patterns)}"
    )

skill_references = sorted({int(number) for number in re.findall(r"§([0-9]+)", SKILL)})
missing_patterns = [
    number for number in skill_references if not 1 <= number <= pattern_count
]
if missing_patterns:
    raise SystemExit(
        f"Point every SKILL.md section reference at 1..{pattern_count}: {missing_patterns}"
    )

# Budget, prose-dash, and relative-link checks across skill Markdown files
skill_bytes = SKILL_PATH.stat().st_size
if skill_bytes >= 24576:
    raise SystemExit(f"Keep SKILL.md under 24 KiB (24,576 B); it has {skill_bytes} B")

skill_words = len(SKILL.split())
if skill_words > 5500:
    raise SystemExit(f"Keep SKILL.md at 5,500 words or fewer; it has {skill_words}")

check_prose_dashes_and_links(SKILL_PATH, SKILL)
for filename in REFERENCE_FILES:
    ref_path = ROOT / "references" / filename
    check_prose_dashes_and_links(ref_path, read_package_file(ref_path))

print(
    f"Humanizer VI package v{skill_version} is valid "
    f"(SKILL.md={skill_bytes:,} B / {skill_words:,} words, {pattern_count} patterns)"
)
