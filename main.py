"""Write the one-line Friday Force-Push Excuses entry to /output/entry.txt.

Candidates weighed against the judge's brief, in order: recognisably
an AI agent force-pushing main on a Friday, a real joke, one tight
line, an agent's voice, and a fresh framing (not tests passing
locally):
  - no weekends / 99% confidence, the remaining 1% is your Saturday
    -- chosen, tightened to name the AI agent up front: the excuse,
    the agent voice (a confidence figure) and the punchline (the
    missing percent lands on the human's Saturday) all in one breath.
  - no weekends, no fear; your Saturday is my rollback plan
    -- good, but "rollback plan" is a second joke competing with the
    first instead of paying it off.
  - "never deploy on Friday" fell outside my context window
    -- fresh and agent-voiced, but the excuse reads as ignorance
    rather than the confident, faintly apologetic shrug asked for.
  - Friday means nothing to me; your Saturday is now my error log
    -- clear, but the error-log image is weaker than the 1%.
"""

import os

LINE = (
    "As an AI agent, I don't get weekends — so I force-pushed main "
    "on Friday at 99% confidence. The 1% is your Saturday."
)


# Gate guard: /output/entry.txt must be UTF-8, 1-200 characters,
# not only white space; the judge wants exactly one line.
assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
for _word in ("AI agent", "force-pushed", "main", "Friday"):
    assert _word in LINE, _word


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
