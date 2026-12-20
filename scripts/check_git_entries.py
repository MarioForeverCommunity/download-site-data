#!/usr/bin/env python3

"""Reject symbolic links, submodules, and other non-regular Git tree entries."""

import subprocess
import sys


ALLOWED_ENTRIES = {
    ("040000", "tree"),
    ("100644", "blob"),
    ("100755", "blob"),
}


def list_tree_entries(revision="HEAD"):
    result = subprocess.run(
        ["git", "ls-tree", "-r", "-t", "-z", revision],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if result.returncode != 0:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(message or f"git ls-tree failed for {revision}")
    return result.stdout


def check_entries(revision="HEAD"):
    violations = []
    output = list_tree_entries(revision)
    for record in output.split(b"\0"):
        if not record:
            continue
        metadata, separator, raw_path = record.partition(b"\t")
        if not separator:
            violations.append(("<unknown>", "<unknown>", "<invalid ls-tree output>"))
            continue
        mode, entry_type, _object_id = metadata.decode("ascii").split(" ", 2)
        path = raw_path.decode("utf-8", errors="backslashreplace")
        if (mode, entry_type) not in ALLOWED_ENTRIES:
            violations.append((mode, entry_type, path))
    return violations


def main():
    revision = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    try:
        violations = check_entries(revision)
    except RuntimeError as error:
        print(f"Unable to inspect Git tree: {error}", file=sys.stderr)
        return 2
    if not violations:
        return 0
    print(
        "Disallowed Git tree entries found. "
        "Only regular files (100644/100755) and directories (040000) are allowed:",
        file=sys.stderr,
    )
    for mode, entry_type, path in violations:
        print(f"  {mode} {entry_type} {path}", file=sys.stderr)
    print(
        "Symbolic links (120000) and submodules (160000) must not be committed.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
