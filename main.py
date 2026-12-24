"""Grandpa napping through his own birthday surprise.

Copies the bundled entry.png (1024x1024, under 1 MiB) to the output
directory the grader points at.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n") or len(data) > 1048576:
        raise SystemExit("entry.png is not a valid in-gate PNG")
    if os.path.abspath(src) != os.path.abspath(dst):
        with open(dst, "wb") as fh:
            fh.write(data)


if __name__ == "__main__":
    main()
