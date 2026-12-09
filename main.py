from os import environ, makedirs, path

LINE = "small refactor: 214 files, 1 semicolon. I wanted to see what would happen."


def publish():
    dest = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(dest, exist_ok=True)
    with open(path.join(dest, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


publish()
