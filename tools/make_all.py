#!/usr/bin/env python3
"""Run the whole generation chain in the right order.

    python tools/make_all.py            diagrams -> site -> build -> check_links -> check_originality -> seo_check
    python tools/make_all.py --quick    diagrams -> site -> build (-> check_links if present)

Steps whose script does not exist yet (check_links.py, check_originality.py) are skipped with a note.
Exits non-zero when any step fails.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def run(script, *args):
    path = os.path.join(HERE, script)
    if not os.path.exists(path):
        print(f"-- skip {script} (not present)")
        return True
    print(f"\n== {script} {' '.join(args)}")
    return subprocess.call([sys.executable, path, *args], cwd=ROOT) == 0


def main():
    quick = "--quick" in sys.argv
    steps = [("diagrams.py", []), ("site.py", []), ("build.py", []),
             ("check_links.py", [] if quick else ["--strict"])]
    if not quick:
        steps += [("link_check.py", []), ("originality_check.py", []), ("company_check.py", []),
                  ("seo_check.py", [])]
    for script, args in steps:
        if not run(script, *args):
            print(f"\nFAILED at {script}")
            sys.exit(1)
    print("\nAll steps finished.")


if __name__ == "__main__":
    main()
