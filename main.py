"""Best AI Shorts Formula — entry program.

Writes one compact, repeatable formula for AI Shorts (278 characters, one
line) to /output/entry.txt, with no trailing newline. Deterministic,
stdlib-only, no network, no randomness, no clock.

Angle: hands-only POV, no voiceover — captions + SFX carry the Short.
Hook plants the open loop in the first two seconds; captions are
word-by-word bold yellow at the bottom with $/times as the proof; the
retention beat map runs the example Short's 02:00/03:30/05:00 beats with a
re-hook at 20s on the loss and an ending that loops back to the same hands.
"""

import os

HOOK = (
    "HOOK 0-2s: hands-only, alarm 06:00, balance up; 'My AI farmed while "
    "I slept', loop 'what it bought'. "
)
CAP = "CAP: word-by-word bold yellow bottom, $/times=proof. "
BEATS = (
    "BEATS: 02:00/03:30/05:00, rehook 20s loss, end balance "
    "+ 'same hands tomorrow'. "
)
TOOLS = "TOOLS: Runway+CapCut+SFX 9:16/30fps cuts<1s."

ENTRY = HOOK + CAP + BEATS + TOOLS


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
