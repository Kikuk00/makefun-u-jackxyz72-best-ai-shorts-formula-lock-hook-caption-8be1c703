"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the 280-char formula for AI Shorts (hook template, caption
system, retention beat map, tool chain) applied beat by beat to the
example Short "I Let My AI Farm a Testnet While I Slept" to
/output/entry.txt.
"""

import os

LINE = (
    "HOOK 0-2s: alarm 06:00, balance moved, text 'My AI farmed while I "
    "slept', loop 'what broke 03:30?' CAPS word-by-word, yellow numbers, "
    "center. BEATS 02:00/03:30/05:00, re-hook 15s, payoff balance+'tomorrow?' "
    "TOOLS CapCut+ElevenLabs 9:16. LOCKS repeat: same frame, caps, map."
)


def main():
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(f"entry length {len(LINE)} out of range 1-280")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
