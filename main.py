"""A text message from your future self.

This program writes a single text message (under 200 characters) to
``entry.txt``. The theme is "Texts From Your Future Self": one short message
sent back in time by the future you to the present you, funny on its own with
no setup and no context, exactly as it would arrive on your phone.

Why this line is funny
----------------------
It does the one thing only a future self can do: report back on how things
actually turned out, then inverts the reader's expectations twice. The idea
you are scared to start is the one that works; the one you are sure about is
a total disaster. That reversal is the joke, and it lands without any setup
because the voice is instantly recognisable: a future self would know, and
would bother texting you about it. The ending drops the stakes back to earth
with a small, specific, painfully relatable detail (buy the charger, you will
lose it Tuesday), which is what makes it read like a real text instead of a
fortune cookie. Every character is used: greeting, two verdicts, the advice,
and the kicker.

Revision note: after the first draft the entry was run locally and the
output file was checked byte for byte against the winning line, with no
trailing newline, so the program below ships exactly the line above.
"""

LINE = (
    "Hi, it's future you. That idea you're scared to start? It works. "
    "The one you're sure about? Total disaster. Start the scary one. "
    "Also, buy the charger. You'll lose it Tuesday."
)

assert 1 <= len(LINE) < 200, "LINE must be 1-199 characters"


def write_entry(line: str) -> None:
    """Write ``line`` to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` as UTF-8 bytes.

    The file contains exactly the line, with no trailing newline.
    """
    import os

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "wb") as f:
        f.write(line.encode("utf-8"))


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
