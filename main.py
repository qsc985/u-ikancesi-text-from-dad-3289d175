"""Text From Dad — a make.fun bounty entry.

The whole entry is one short text message: the reply a dad sends back
to his kid. It opens like a normal reply ("Great."), then immediately
pivots — the way real dads do — into unsolicited car advice, a
Saturday summons, and a donut order with standards. The "- Dad"
sign-off is non-negotiable: every real dad signs his texts like a
business letter, even in a thread where he is the only other person.
"""

import os

# The line itself. Kept comfortably under the 160-character limit so it
# reads like one punchy text, not a paragraph. The comedy is in the
# pivot: congratulations last exactly one word before the check engine
# light becomes the real subject, and the donut specification at the
# end ("not the gas station ones") is pure dad — a man with a ranking
# system for everything, including pastries he is not paying for. The
# added "the" matters: dad is not speaking in shorthand, he is issuing
# a specification, and specifications get their articles.
LINE = (
    "Great. While I have you, that check engine light isn't a "
    "suggestion. Bring it by Saturday. And bring the good donuts, "
    "not the gas station ones. - Dad"
)


def main():
    """Write the dad text to entry.txt in the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
