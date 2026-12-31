"""Love in the Express Lane

The bus lied to a cute double-decker and said it was the Airport Express.
Now the double-decker is right behind it, and stopping at a CVS would
give the game away.

Rejected drafts

* The bus had just rocked a baby to sleep and its brakes do a pterodactyl
  impression. The sound was funnier out loud than on the page.
* The back doors were on strike and the front doors refused to be scabs.
  That explained why the doors stayed shut, but the bus could still pull over.
* A pigeon was dodging the fare. The pigeon stole the scene, and driving
  past a paying passenger did little to solve the problem.
* The bus was too superstitious to take a thirteenth passenger. Once the
  reader heard the number, the punchline was easy to guess.

After critique and judge scoring, I sharpened the original "I may have
told her I was an express" by naming the Airport Express. The CVS gives
the joke a second beat as the bus acts offended at being asked to stop.
"""

import os
from pathlib import Path


SENTENCE = (
    "I saw you waving, but that cute double-decker behind me thinks I'm the "
    "Airport Express, and you want me to stop at a CVS?"
)


def main():
    assert 1 <= len(SENTENCE) <= 280
    assert SENTENCE == SENTENCE.strip()
    assert SENTENCE.splitlines() == [SENTENCE]
    assert SENTENCE[-1] in ".!?" and not any(c in ".!?" for c in SENTENCE[:-1])

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
