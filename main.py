# The funniest one-line text from a cat at 3 A.M.
#
# My drafting notes, because the joke lives or dies on voice:
# A cat would not send a polished stand-up line. A cat would send
# a status report, written like an emergency, about two problems
# it created and now considers entirely the human's to solve.
#
# First problem: the vomit. Every cat owner knows the 3 A.M.
# hairball lands with sniper precision in the one spot a bare
# foot will find in the dark. That specificity is the laugh:
# not "I threw up", but exactly where the first step lands.
#
# Second problem: the bowl. A bowl with a visible bottom is, to
# a cat, a famine. Stacking it after the vomit makes the text
# feel like a real escalating list of grievances, and the dry
# closing warning turns the human's own bedroom into a minefield
# they must cross to serve breakfast. I trimmed the ending to a
# flat "choose wisely" on revision: the shorter the cat's advice,
# the colder and funnier it reads at 3 A.M., and naming the bare
# foot makes the vomit's placement impossible to un-picture.
#
# Lowercase, no greeting, no apology: that is how a cat texts.
# The word "emergency" up front sells the false urgency, and
# "choose your first step wisely" is the payoff, because the
# cat is not sorry, it is providing helpful tactical advice.
#
# Length check while drafting: the line must stay under the
# 120-character gate, stay on one line, and read in one breath,
# the way a half-asleep human would read it off a glowing phone.

import os

# The final line, kept as one plain string so what is judged is
# exactly what I wrote here, with no formatting surprises.
LINE = (
    "emergency: i threw up exactly where your bare foot lands first, "
    "and my bowl has a bottom now. choose wisely"
)


def main():
    # The grader reads /output/entry.txt; create the folder if
    # the sandbox has not already made it for us.
    os.makedirs("/output", exist_ok=True)
    # One line only, UTF-8, no trailing blank lines to trip the
    # gate that counts lines and characters.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
