import os

ENTRY = """Its code review process is rigorous: it writes the code, it reviews the code, and it has never once requested changes."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Guard: create output dir; fall back to cwd if it is not writable.
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.path.isdir(out_dir):
            raise OSError("output path is not a directory")
        _probe = os.path.join(out_dir, ".write-probe")
        with open(_probe, "w", encoding="utf-8") as _pf:
            _pf.write("")
        os.remove(_probe)
    except OSError:
        out_dir = os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
