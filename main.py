"""Entry for "The Funniest 2030 Prediction in One Line" on make.fun.

Gate (from the kit RULES.txt):
- This program writes /output/entry.txt (falling back to ./output/entry.txt
  when /output is not writable).
- The file must be UTF-8 text of 1 to 160 characters, not only whitespace.
- Only a valid entry goes before the judge.

Judge brief, in short:
- One funny, realistic one-line prediction about the world in 2030,
  wholesome enough for all ages, like a headline a reasonable person could
  imagine reading in 2030: believable enough to sting, gentle enough to
  share with family.
- Pairwise criteria, most important first: (1) on subject, (2) wit through
  surprise, specificity or a wry twist rather than a generic future joke,
  (3) believability as a plausible slice of ordinary 2030 life,
  (4) wholesomeness / warmth, G-rated, (5) punch: one tight line, no wasted
  setup, reads well out loud. Length for its own sake does not count.

Candidates considered (all one line, English, wholesome):
1. "In 2030, my robot barista will remember my order, my birthday, and my
   promise last Tuesday to cut back on caffeine."
   Specific and believable, but robot baristas are named in the brief, so
   the field will be full of them; the twist is also a familiar one.
2. "By 2030 the self-driving bus will politely refuse to leave until
   everyone has found their seat and their dignity."
   Warm, but "dignity" is abstract rather than visual, and buses are
   another example straight from the brief.
3. "In 2030, drone delivery will be instant, except the one package I
   actually need, which will tour the whole neighborhood first."
   Relatable, but it is really a joke about today's couriers with a drone
   pasted on, so believability as a 2030 slice is weaker.
4. "In 2030, meetings will be run by AI assistants, who will schedule
   follow-ups with each other and leave us out entirely."
   A good office-life sting, but slightly longer setup and less visual.
5. "In 2030, my car will drive itself to work, drop me off, then go find
   cheaper parking and a better life."
   Funny twist, but a car wanting "a better life" drifts toward sci-fi
   personification and away from ordinary-life plausibility.
6. "In 2030, my smart fridge will order the milk before we run out and
   quietly remove the cake from the list I made at midnight."
   Specific and gentle; a close runner-up, though the laugh is softer.
7. "In 2030, kids will ask AI to do their homework, and the AI will ask if
   they have tried reading the question first."
   Believable and warm; also a runner-up, but homework-AI jokes are an
   obvious first idea many entrants will reach for.
8. "By 2030, my calendar AI will decline meetings for me, then apologize
   to the other calendar AIs in a group chat."
   Wry and plausible, but it needs a beat of explanation to land.
9. "In 2030, my phone will translate my dog's bark, and it will mostly be
   dramatic reviews of the vacuum robot."
   Cute, but talking-dog translation is a wild leap, so it loses on
   believability against a grounded line.
10. "In 2030, Grandma will video-call us through her smart glasses, still
    holding them at arm's length to see us better."
    CHOSEN. It avoids the brief's own examples, so it should stand out in
    pairwise comparisons. The gag is visual and specific: glasses meant to
    be worn, held away from the face out of habit, exactly how people hold
    a phone too close or too far today. Smart glasses by 2030 are a
    plausible slice of ordinary life, the behavior will not change, and
    that continuity is the sting. It is warm, G-rated, family-shareable,
    and the twist lands in the final words with no wasted setup.

Final line: candidate 10, unchanged. It is one sentence, one line, no
internal newline, and comfortably inside the 160-character cap.
"""

import os

ENTRY = (
    "In 2030, Grandma will video-call us through her smart glasses, "
    "still holding them at arm's length to see us better."
)


def main() -> None:
    # Gate checks, mirroring the sealed scorer.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    encoded = ENTRY.encode("utf-8")  # raises if not encodable as UTF-8
    assert encoded.decode("utf-8") == ENTRY

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_path = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

    print(f"wrote {out_path}")
    print(f"entry ({len(ENTRY)} characters): {ENTRY}")


if __name__ == "__main__":
    main()
