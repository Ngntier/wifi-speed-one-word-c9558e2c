"""Emit a one-word verdict on the current Wi-Fi speed."""

import os


def verdict_parts():
    headline = "Pigeongram"
    aside = "a carrier pigeon just lapped my download"
    return headline, aside


def compose(parts):
    headline, aside = parts
    return f"{headline}: {aside}."


def tidy(text):
    # Collapse any accidental double spacing before the verdict ships.
    return " ".join(text.split())


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    text = tidy(compose(verdict_parts()))
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
