import os

EXCUSE = """Sorry, boss \u2014 can't come in today: my fever is 102, and my doctor says if it hits 103 I have to name it."""


def main() -> None:
    if not 1 <= len(EXCUSE) <= 160:
        raise SystemExit(f"excuse length out of range: {len(EXCUSE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
