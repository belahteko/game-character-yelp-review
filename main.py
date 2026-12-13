"""Write the game character's one-line Yelp review to /output/entry.txt.

Falls back to a local entry.txt in the current working directory when
/output cannot be written (for example, during local testing).
"""

from pathlib import Path

# Three candidates were drafted and scored on character point of view,
# star-rating energy, one concrete player habit, and whether the joke
# lands in a single line (the brief, in that order):
#   A. Hoarding loot, two stars (92/100): 400 health potions, none
#      drunk mid-boss. Instantly recognisable player habit, and the
#      character is the one paying for it.
#   B. AFK, two stars (88/100): left standing in a tavern for six
#      hours until the NPCs treat the character as a coat rack.
#      Fresh image, but the habit is passive, so the review has less
#      grievance driving it.
#   C. Skipping cutscenes, four stars (85/100): skips every cutscene,
#      then asks who the villain is. Sharp contrast, though the
#      betrayal-rehearsal ending explains the joke more than it
#      lands it.
# Candidate A won: the habit is universal, the stakes are the
# character's own health bar, and the verdict writes itself.
# Revision pass: "die with a full backpack" and "not a museum" only
# restated the hoarding; "die rich" plus "not a retirement fund"
# reframes the potions as savings the player is protecting, so the
# last clause is the punchline instead of a second description.
LINE = (
    "★★☆☆☆ Player owns 400 health potions, refuses to drink one "
    "mid-boss, would rather die rich than heal — this is a dungeon, "
    "not a retirement fund."
)

# Competition gate: one line, 1-199 characters.
MAX_CHARS = 199


def main() -> None:
    # Gate checks, mirroring the scorer: one line, 1-199 characters,
    # and not only white space.
    assert 1 <= len(LINE) <= MAX_CHARS
    assert "\n" not in LINE
    assert LINE.strip() == LINE and LINE.strip()
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
