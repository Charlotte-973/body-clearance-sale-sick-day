#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Candidates drafted and dueled pairwise against the judge brief
(funniest first, then hardest immediate impact / clean punchline):
  A. "Sorry, I can't come in today - both ends are in active
      competition, and neither is winning."
  B. "I can't come in; I ate gas-station sushi at 2 a.m. and my
      stomach is negotiating with the toilet like a hostage crisis."
  C. "Sorry boss, I coughed so hard I pulled a muscle in my dignity
      and now even my shadow is limping."
  D. "I can't come in today: my stomach called an emergency meeting
      and the agenda says I may not leave the bathroom."
  E. "Sorry, I can't come in today: I sneezed, coughed and threw up
      at once - my body is having a clearance sale."

Duel notes: B is vivid but the hostage image needs a beat to parse;
C is charming but abstract; D's meeting metaphor is relatable yet
soft. A is deadpan and instant, but E stacks three recognizable
symptoms into one escalating image and ends on the punchline, so E
lands hardest in a head-to-head. E wins.

Revision after first test run: E stopped at "clearance sale", which
sets up the joke without cashing it. Appending "and everything must
go" completes the retail metaphor, adds the gross implication
without explaining it, and puts the hardest hit on the final words
-- a clear win over the first version in a direct duel, still well
under the 160-character gate.
"""

import os
import stat

ENTRY = (
    "Sorry, I can't come in today: I sneezed, coughed and threw up "
    "at once \u2014 my body is having a clearance sale and everything must go."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
