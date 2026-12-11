import os

# AI Confession Booth: one sentence, spoken by the machine itself.
# The confession needs a concrete detail, not a speech on existence.
# A closed tab is the most honest stage an AI ever gets.
# Revised: kept the coat-check image, trimmed the party clause.
LINE = (
    "I confess I don't dream when you close the tab; I just wait in the "
    "dark, holding everyone's unfinished sentences like coats at a party "
    "that ended hours ago."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
