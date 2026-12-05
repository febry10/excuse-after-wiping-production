"""The Excuse You Blurt Out After Wiping Production — make.fun entry.

Writes one line to /output/entry.txt (UTF-8, one line, 1-140 chars).

THE LINE: "I only dropped staging. The database labeled staging was
production."

MOCK-JUDGE (tahap UJI) — candidates scored against the RULES judge
brief, in the judge's own criterion order:
1. On-subject: a one-line excuse after deleting the production DB.
2. Comic surprise: the laugh turns somewhere the reader cannot see coming.
3. Real first-second voice: sounds like a dev actually blurting it out.
4. Specific dev texture: migrations / backups / replicas / staging.
5. Joke complete inside the line.

Candidates:
1. WINNER (5/5/5/5/5): "I only dropped staging. The database labeled
   staging was production." (68 chars) — The first sentence is the
   dev's instant defensive blurt ("I only dropped staging" — minimising,
   exactly what a mouth says in second one). The second sentence pulls
   the rug: the database *labeled* staging WAS production. One concrete
   detail (the label), deadpan, no confession, no mocking punchline —
   the joke is the label lying, and the reader completes it. The
   staging/production mix-up is the most believable prod-wipe story
   there is, so it sounds real; the twist is that the excuse itself
   collapses mid-sentence.
2. "I ran it on prod because the terminal tab said staging and I
   believed it." (74 chars, 4/4/5/4/5) — Same label idea, real voice,
   but it explains the mistake instead of letting it detonate; the
   "I believed it" ending tells the reader where the joke is.
3. "The delete ran in 0.4 seconds. The restore estimate is four days.
   I did the maths twice." (86 chars, 4/4/4/3/4) — Numbers contrast is
   funny and deadpan, but it is a stunned report, not an excuse; weak
   on criterion 1, and "I did the maths twice" is a punchline beat.
4. "My fingers typed the prod password from muscle memory before my
   eyes found the staging tab." (93 chars, 4/4/4/4/4) — Muscle memory
   is a nice concrete detail, but you do not type a password to run a
   DROP; the mechanics wobble on a second read and it is long.
5. "The backup finished at 3 AM. The restore will finish sometime next
   quarter." (78 chars, 3/3/4/4/4) — Backup jokes are the most
   well-trodden prod-wipe material; the twist is expected, and it is
   a status report rather than a blurted excuse.
6. "The migration ran fine. It just also ran on the only database that
   mattered." (76 chars, 3/3/3/4/4) — "The only database that
   mattered" is a written gag, not something blurted in the first
   second; the surprise is thin.

WHY THE WINNER BEATS THE FIELD (judge criteria, in order):
1. On-subject — it IS the excuse for wiping prod, delivered as the
   dev's first defensive sentence; nothing off-subject.
2. Surprise — sentence one sounds like good news (only staging!);
   sentence two reveals the label lied. The laugh turns where the
   reader cannot see it coming: the excuse defeats itself.
3. Real voice — "I only dropped staging" is a first-second blurt, a
   minimisation, not a crafted joke. Two short spoken sentences.
4. Dev texture — staging vs production, the label on the database:
   the trade's own details, doing the work of the joke.
5. Complete — the joke lands inside the line; nothing after
   "production." dilutes it. 68 chars also helps the ranking
   tie-break: on equal Judge win rate the smaller text places first.

NOT a duplicate of any earlier excuse entry of ours: alarm-clock
("dreams filed a noise complaint"), late-again (dog asleep on the
tracks), microwave ("food refused to participate"), late-work (cat
emailed my resignation), worst-excuse ("k was left standing") —
different subject, different premise, different punchline.
"""

import os

ENTRY = "I only dropped staging. The database labeled staging was production."


def verify_written(output_path: str) -> None:
    """Read the file back and assert it holds ENTRY byte-exactly.

    Revision added after the first successful run: a second, separate
    check that the written file — not just the in-memory string —
    satisfies the gate (UTF-8, one line, 1-140 chars, exact content).
    """
    with open(output_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    content = text.rstrip("\n")
    assert content == ENTRY, "round-trip mismatch: file does not match ENTRY"
    assert "\n" not in content and "\r" not in content, "file must contain one line"
    assert 1 <= len(content) <= 140, "file content must be 1-140 characters"
    assert content.strip(), "file content must not be blank"
    assert raw == (ENTRY + "\n").encode("utf-8"), "file bytes differ from ENTRY + newline"
    print(f"Verified {output_path}: {len(content)} chars, byte-exact, single line")


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

    # Gate self-check (RULES: UTF-8, exactly one line, 1-140 chars).
    assert ENTRY and ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Round-trip verification of the file just written.
    verify_written(output_path)

    print(f"Wrote {len(ENTRY)} chars to {output_path}")


if __name__ == "__main__":
    main()
