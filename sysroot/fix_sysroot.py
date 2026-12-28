#!/usr/bin/env python3
import os
import sys

def main() -> int:
    if len(sys.argv) != 2:
        print("usage: fix_sysroot_links.py <sysroot_dir>", file=sys.stderr)
        return 2

    root = os.path.realpath(sys.argv[1])
    rewritten = 0
    removed_dangling = 0

    for dirpath, dirnames, filenames in os.walk(root):
        for name in dirnames + filenames:
            link_path = os.path.join(dirpath, name)
            if not os.path.islink(link_path):
                continue

            target = os.readlink(link_path)
            if not target.startswith("/"):
                continue

            # Map /foo/bar -> <root>/foo/bar (never escapes root)
            candidate = os.path.join(root, target.lstrip("/"))
            if os.path.lexists(candidate):
                rel = os.path.relpath(candidate, os.path.dirname(link_path))
                os.unlink(link_path)
                os.symlink(rel, link_path)
                rewritten += 1
            else:
                os.unlink(link_path)
                removed_dangling += 1

    print(f"rewritten={rewritten} removed_dangling={removed_dangling}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
