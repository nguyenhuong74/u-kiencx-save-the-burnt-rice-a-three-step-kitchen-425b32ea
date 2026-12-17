import os


"""Save the Burnt Rice: write a three-step kitchen rescue to /output/entry.txt.

Exactly three steps, validated against the 1-280 character gate before
writing, so every run produces byte-identical output.
"""

ENTRY = (
    "1. Off the heat, lid on: rest 5 minutes, damp towel under the lid to "
    "soak up smoke. 2. Spoon only the pale top layer into a clean bowl "
    "\u2014 never scrape; leave a buffer above the char. 3. Fluff gently, "
    "air 2 minutes to shed the burnt smell, cover with a clean towel, and serve."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    payload = text + "\n"
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(payload)
            return
        except OSError:
            continue
    print(text)


if __name__ == "__main__":

    main()
