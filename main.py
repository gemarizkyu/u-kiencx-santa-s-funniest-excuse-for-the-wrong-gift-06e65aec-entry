"""Santa explains one very wrong present in a single line.

The bounty gate accepts UTF-8 text of 1 to 200 characters in
/output/entry.txt. This program writes exactly one such line, in
Santa's own flustered voice: two wish lists got swapped in the
sleigh, so a child wakes up to denture glue while Grandma gets
the skateboard she never asked for.
"""

from pathlib import Path

# The mix-up is the whole joke, so it arrives first; the laugh is
# saved for the thank-you note at the end, where Grandma turns out
# to be delighted with a gift meant for somebody much younger.
EXCUSE = (
    "Ho ho ho, sorry, sweetheart — I mixed your list up with "
    "Grandma's, so enjoy the denture glue; she sends thanks "
    "for the skateboard."
)

MAX_CHARS = 200


def validate(text):
    """Refuse anything the gate would refuse, before writing it."""
    if not text.strip():
        raise ValueError("Santa cannot just shrug silently")
    if "\n" in text or "\r" in text:
        raise ValueError("one excuse, one line, no footnotes")
    if len(text) > MAX_CHARS:
        raise ValueError("excuse runs to %d characters" % len(text))
    return text


def main():
    line = validate(EXCUSE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
