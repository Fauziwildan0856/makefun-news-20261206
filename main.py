"""Publisher for "The World in One Page - 6 December 2026".

Copies the finished one-page newspaper image (image.png, shipped next to
this file) to the grader's output directory as entry.png, verifying its
SHA-256 before and after the copy so the judged bytes are exactly the
image that was built for 6 December 2026.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "7ce9ac76dcb30ae9ce76e2e3944b9c9a542c7cf941fc19cc76532134a059aab1"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    """Return the SHA-256 hex digest of the file at path, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "image.png")

    if not os.path.isfile(source):
        print("ERROR: image.png not found next to main.py", file=sys.stderr)
        return 1

    source_size = os.path.getsize(source)
    if source_size == 0:
        print("ERROR: image.png is empty", file=sys.stderr)
        return 1

    with open(source, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        print("ERROR: image.png is not a PNG file (bad magic bytes)",
              file=sys.stderr)
        return 1

    if sha256_of(source) != EXPECTED_SHA256:
        print("ERROR: image.png sha256 mismatch, refusing to copy",
              file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")

    shutil.copyfile(source, target)

    if os.path.getsize(target) != source_size:
        print("ERROR: entry.png size mismatch after copy", file=sys.stderr)
        return 1
    if sha256_of(target) != EXPECTED_SHA256:
        print("ERROR: entry.png sha256 mismatch after copy", file=sys.stderr)
        return 1

    print("OK: entry.png written (%d bytes), sha256 verified." % source_size)
    return 0


if __name__ == "__main__":
    sys.exit(main())

