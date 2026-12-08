"""Best AI Shorts Formula -- Lock Hook, Caption & Retention (280 chars or fewer).

A compressed, repeatable formula for 60-second-or-under AI Shorts, applied
beat by beat to the 30-second example Short "I Let My AI Farm a Testnet
While I Slept": the hook lock (first-two-seconds template), the caption
lock (word-by-word style rules), the retention lock (second-by-second beat
map with a named re-hook and a payoff ending), the tool chain, and how the
three locks carry into the next Short of the series. The program writes the
formula to entry.txt under the output directory the harness provides, and
refuses to write anything that breaks the 280-character gate.
"""

import os

LIMIT = 280

# The formula, compressed to fit the gate: hook template (opening frame,
# first line, open loop), caption rules (word-by-word, bold white, low,
# yellow on the money), retention beats for the example Short (alarm and
# balance, the agent's 02:00/03:30/05:00 moves, the failure, the balance
# now and tomorrow's question), the tool chain, and the series carry.
FORMULA = (
    "HOOK: 06:00 alarm, 'AI farmed overnight\u2014how much?' "
    "CAPS word-by-word bold white low, yellow $. "
    "BEATS 0-5 alarm/bal; 5-15 agent 02:00/03:30/05:00, "
    "re-hook 'it broke'; 15-25 fail; 25-30 balance, "
    "'tomorrow: repeat?' TOOLS AI-gen, TTS, CapCut 9:16/30fps. "
    "NEXT opens on yesterday's Q."
)


def validate(formula):
    """Refuse anything the gate would refuse, before writing it."""
    if not formula.strip():
        raise SystemExit("refusing to write a blank entry")
    if formula != formula.strip():
        raise SystemExit("entry must not carry leading or trailing space")
    if len(formula) > LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(formula), LIMIT)
        )
    if "\n" in formula or "\r" in formula:
        raise SystemExit("entry must be a single line")
    if formula[-1] not in ".!?":
        raise SystemExit("entry must end with terminal punctuation")
    for marker in ("HOOK:", "CAPS", "BEATS", "TOOLS", "NEXT"):
        if marker not in formula:
            raise SystemExit("entry must keep the %s section" % marker)
    for beat in ("02:00", "03:30", "05:00"):
        if beat not in formula:
            raise SystemExit("entry must keep the agent's %s beat" % beat)


def describe(formula):
    """One line of diagnostics for the local run: length and sections."""
    sections = sum(1 for m in ("HOOK:", "CAPS", "BEATS", "TOOLS", "NEXT")
                   if m in formula)
    return "entry: %d chars, %d words, %d sections" % (
        len(formula),
        len(formula.split()),
        sections,
    )


def main():
    validate(FORMULA)
    print(describe(FORMULA))
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FORMULA)


if __name__ == "__main__":
    main()
