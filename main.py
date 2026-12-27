"""Bigger than the lighthouse.

One picture: a penguin on the night shift alone at a tiny lighthouse,
keeping the lamp lit for sleepy boats. The artwork was generated with an
image model for this entry and ships beside this program as entry.jpg
(1024x1024 JPEG). This program copies it to /output/entry.png, which the
gate accepts as a whole JPEG of at most 1 MiB.
"""

import os
import shutil
import sys

ASSET_NAME = "entry.jpg"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1024 * 1024


def find_asset():
    """Locate entry.jpg next to this file or in the working directory."""
    here = os.path.dirname(os.path.abspath(__file__))
    for folder in (here, os.getcwd()):
        candidate = os.path.join(folder, ASSET_NAME)
        if os.path.isfile(candidate):
            return candidate
    return None


def check_asset(path):
    """Refuse anything that is not a whole JPEG within the size gate."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError("entry.jpg size %d outside gate" % size)
    with open(path, "rb") as handle:
        magic = handle.read(3)
    if magic != b"\xff\xd8\xff":
        raise ValueError("entry.jpg is not a JPEG")
    return size


def output_dir():
    """Use /output in the grader; fall back to ./output for local runs."""
    target = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    try:
        os.makedirs(target, exist_ok=True)
        probe = os.path.join(target, ".write-probe")
        with open(probe, "wb") as handle:
            handle.write(b"ok")
        os.remove(probe)
        return target
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    asset = find_asset()
    if asset is None:
        print("entry.jpg not found", file=sys.stderr)
        return 1
    size = check_asset(asset)
    destination = os.path.join(output_dir(), OUTPUT_NAME)
    shutil.copyfile(asset, destination)
    written = os.path.getsize(destination)
    if written != size:
        print("copy truncated: %d != %d" % (written, size), file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (destination, written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
