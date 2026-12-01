"""One-star review of Planet Earth.

Writes the review line to the grader's output file, honouring every
output path the grader may hand us.
"""

import os


def one_star_review():
    """The single review line, kept byte-identical on every output path."""
    return (
        "One star. Lovely sunsets, but the rent is oxygen, "
        "the neighbours upstairs keep dropping asteroids, "
        "and checkout is non-refundable."
    )


def pick_target_path():
    """Pick where entry.txt goes, in grader priority order.

    ENTRY_OUT may name a file or a directory; then MAKEFUN_OUTPUT_DIR;
    then the writable /output/entry.txt; cwd/entry.txt is the last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if entry_out.endswith(os.sep) or os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    return os.path.join("/output", "entry.txt")


def emit_review(path, line):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    line = one_star_review()
    try:
        emit_review(pick_target_path(), line)
    except OSError:
        emit_review(os.path.join(os.getcwd(), "entry.txt"), line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
