"""Reject files that should never enter the public repository or Pages source.

This is a guardrail, not a substitute for a human review or GitHub secret scanning.
"""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_ROOTS = {
    ".cursor", ".github", "_layouts", "_questions", "assets", "docs",
    "experiments", "scripts", "results",
}
ALLOWED_FILES = {".gitignore", "_config.yml", "README.md", "CONTRIBUTING.md", "LICENSE", "index.html"}
ALLOWED_SUFFIXES = {".css", ".csv", ".html", ".json", ".md", ".mdc", ".py", ".svg", ".txt", ".yaml", ".yml"}
PRIVATE_NAMES = {".env", ".DS_Store"}
SECRET_MARKERS = (
    re.compile(rb"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"),
    re.compile(rb"\b(?:ghp_|github_pat_|hf_)[A-Za-z0-9_]{20,}"),
    re.compile(rb"\bsk-[A-Za-z0-9]{20,}"),
    re.compile(rb"(?i)authorization\s*:\s*bearer\s+[A-Za-z0-9._-]{16,}"),
)


def main() -> int:
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).split(b"\0")
    failures: list[str] = []
    for raw in filter(None, paths):
        name = raw.decode("utf-8")
        path = Path(name)
        if (name not in ALLOWED_FILES and (path.parts[0] not in ALLOWED_ROOTS or path.suffix not in ALLOWED_SUFFIXES)):
            failures.append(f"Unapproved public path: {name}")
            continue
        if any(part in PRIVATE_NAMES or part.startswith(".env.") for part in path.parts):
            failures.append(f"Private file name: {name}")
            continue
        data = (ROOT / path).read_bytes()
        if len(data) > 10_000_000:
            failures.append(f"File exceeds public review limit (10 MB): {name}")
        if any(pattern.search(data) for pattern in SECRET_MARKERS):
            failures.append(f"Potential credential: {name}")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"Reviewed public file boundary: {len(paths) - 1} tracked files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
