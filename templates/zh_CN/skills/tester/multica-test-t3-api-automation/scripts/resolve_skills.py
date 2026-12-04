"""Locate a platform skill in a mounted or repository skills directory."""

import os
from pathlib import Path


def resolve_skill_dir(skill_name: str, caller_skill_dir: Path) -> Path:
    skills_root = os.environ.get("MULTICA_SKILLS_ROOT")
    candidates = []
    if skills_root:
        root = Path(skills_root).expanduser()
        candidates.extend((root / skill_name, root / "platform" / skill_name))

    sibling_root = caller_skill_dir.resolve().parent
    candidates.extend((
        sibling_root / skill_name,
        sibling_root.parent / "platform" / skill_name,
    ))

    for candidate in candidates:
        if (candidate / "SKILL.md").is_file():
            return candidate.resolve()

    raise FileNotFoundError(
        f"Cannot locate skill '{skill_name}'. Set MULTICA_SKILLS_ROOT "
        "or mount the platform skill alongside the calling skill."
    )
