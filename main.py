# SPDX-License-Identifier: MIT
import os

TEXT = "It prints test pages perfectly; it's only allergic to documents with consequences."


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(name)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    if not TEXT.strip() or len(TEXT) > 160 or "\n" in TEXT:
        raise ValueError("entry must be one non-empty line within the gate")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
