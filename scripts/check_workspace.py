"""Validate the repository's initial structure without network access."""
from pathlib import Path
import sys

REQUIRED = (
    "README.md", "AGENTS.md", "PROJECT_STATUS.md", "CHANGELOG.md",
    ".gitignore", ".env.example", "SECURITY.md", "NOTICE.md",
    "project/ROADMAP.md", "project/BACKLOG.md", "project/TRACEABILITY.csv",
    "docs/development/GENTLE_SHELL.md", "docs/development/WORKFLOW.md",
    "docs/product/PRD.md", "docs/adr/README.md", "thesis/main.tex",
    "thesis/metadata.tex", "thesis/original/README.md",
    "thesis/chapters/01-problem.tex", "thesis/chapters/02-theoretical-framework.tex",
    "thesis/chapters/03-architecture.tex", "thesis/chapters/04-evaluation.tex",
    "apps/desktop/README.md", "services/README.md", "infrastructure/README.md",
    "research/data-sources/README.md", "experiments/protocols/TEMPLATE.md",
    "experiments/results/EVIDENCE_MANIFEST.csv"
)


def missing_files(root: Path) -> list[str]:
    return [name for name in REQUIRED if not (root / name).is_file()]


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    missing = missing_files(root)
    if missing:
        print("Missing required files: " + ", ".join(missing), file=sys.stderr)
        return 1
    print(f"Workspace structure OK ({len(REQUIRED)} required files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
