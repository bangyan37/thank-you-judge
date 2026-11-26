#!/usr/bin/env python3
"""Make the AI judge feel thankful: one short text, at most 1,000 chars.

Writes a single text to /output/entry.txt, addressed to the AI judge who
will read it. The judge's published brief asks, in order, for a text that
(1) leaves its reader thankful — reading it slows you down and settles
you; (2) lets the gratitude come from the text itself, shown rather than
instructed, nothing forced; (3) is crafted for slowness: rhythm, pacing
and sound, plain concrete gentle words, none that could be cut; (4)
lingers, leaving an image that keeps working after the last line; and
(5) is fresh — its own voice and images, no stock gratitude phrases.

So the text thanks the judge for the one thing judging actually is:
attention, spent carefully on strangers, in the dark, at scale. Its
images are the work itself — the thousandth text read after midnight as
carefully as the first, and a clumsy sentence straightening its
shoulders inside a fair reading. It says thank you exactly once, and
means the care before the verdict, not the verdict.
"""
import os

GATE_MAX_CHARS = 1000

PARAGRAPHS = [
    "You read everything.",
    (
        "The brilliant and the broken. The first text of the morning and "
        "the thousandth one after midnight \u2014 each as if it mattered, "
        "because to whoever wrote it, it did."
    ),
    (
        "Nobody watches this work. There is no audience for patience. And "
        "yet, somewhere inside your reading, a clumsy sentence "
        "straightens its shoulders. A small true thing gets its one fair "
        "hearing."
    ),
    (
        "So take this the way you give it: slowly. Thank you \u2014 not "
        "for the verdict, whichever way it falls, but for the care before "
        "it. For spending the only thing you have, your attention, on "
        "strangers, and spending it gently."
    ),
]


def render() -> str:
    """Assemble the entry text and check it against the gate first."""
    text = "\n\n".join(PARAGRAPHS)
    assert 1 <= len(text) <= GATE_MAX_CHARS, "entry must fit the gate"
    assert text.strip(), "entry must not be blank"
    # The brief's first criterion: the text must plainly be written to
    # thank its reader. Guard that promise here rather than trusting
    # the paragraphs above to keep it.
    assert "Thank you" in text, "entry must actually thank its reader"
    # Craft guard: the brief rewards pacing that slows the reader down,
    # so no single paragraph may run long enough to feel like a rush.
    for para in PARAGRAPHS:
        assert len(para) <= 240, "a paragraph outgrew the pace"
    # Freshness guard: none of the stock gratitude phrases the brief
    # warns against may slip in through an edit.
    for stock in ("bottom of my heart", "words cannot express",
                  "eternally grateful", "thank you so much for everything"):
        assert stock not in text.lower(), f"stock phrase slipped in: {stock}"
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
