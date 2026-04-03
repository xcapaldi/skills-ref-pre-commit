"""Pre-commit hook that validates skill directories using skills-ref."""

import sys
from pathlib import Path

from skills_ref import validate


def find_skill_roots(filenames: list[str]) -> list[Path]:
    """Return unique skill root directories from the list of changed files.

    A skill root is any ancestor directory (or the file's own parent) that
    contains a SKILL.md file.
    """
    skill_roots: set[Path] = set()
    for filename in filenames:
        path = Path(filename).resolve()
        # Walk from the file's directory up to the filesystem root.
        for directory in [path if path.is_dir() else path.parent, *path.parents]:
            if (directory / "SKILL.md").exists():
                skill_roots.add(directory)
                break  # Use the closest ancestor with SKILL.md
    return sorted(skill_roots)


def main() -> int:
    filenames = sys.argv[1:]
    if not filenames:
        return 0

    skill_roots = find_skill_roots(filenames)
    if not skill_roots:
        return 0

    exit_code = 0
    for skill_dir in skill_roots:
        errors = validate(str(skill_dir))
        if errors:
            print(f"skills-ref: validation failed for '{skill_dir}':", file=sys.stderr)
            for error in errors:
                print(f"  - {error}", file=sys.stderr)
            exit_code = 1
        else:
            print(f"skills-ref: '{skill_dir}' OK")

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
