"""Funniest excuse for oversleeping (<=120 chars).

Rubric, in order: (1) works as an oversleeping excuse, (2) fresh comic
turn, (3) lands in one reading, (4) specific concrete detail,
(5) tight rhythmic wording. Each scored /10, total /50.

Candidates scored:
1. "Twelve pounds of cat sat on my face at 6:58, purred in my alarm's
   exact key, so I snoozed her twice."
   1:10 clear cause  2:9 snoozing a cat is new  3:9 instant image
   4:10 weight+time+key  5:9 three-beat rhythm        = 47/50 WINNER
2. "I dreamed I woke at six, commuted in, and got praised for being
   early, so I stayed to finish the shift."
   1:10 2:8 dream-shift known-ish 3:10 4:8 5:8        = 44/50
3. "My weighted blanket won custody of me at 3am; the alarm's
   visitation rights start at noon."
   1:9 2:9 3:8 legal turn needs a beat 4:9 5:8        = 43/50
4. "I woke at six, blinked once, and somehow signed a three-hour
   lease with my pillow."
   1:9 2:8 3:9 4:7 5:9                                = 42/50
5. "My sleep app gave me 98% deep sleep; waking up would have ruined
   my only perfect score all year."
   1:9 2:8 3:8 4:9 5:7                                = 41/50
6. "I delegated waking up to Future Me. He read the message at seven,
   started typing, and vanished."
   1:8 2:8 3:8 4:7 5:8                                = 39/50
7. "I negotiated a dawn treaty with my alarm at six and woke to find
   it had annexed three hours."
   1:9 2:7 3:8 4:7 5:8                                = 39/50
8. "My phone updated overnight, filed my alarm under Later, and
   wished me a restful morning."
   1:10 2:6 update excuse familiar 3:8 4:7 5:8        = 39/50
9. "The neighbour's rooster overslept too, so my usual 6am backup
   singer never showed."
   1:9 2:7 3:8 4:8 5:7                                = 39/50
10. "I dreamed the alarm was a fire drill, calmly evacuated into a
    deeper sleep, and missed roll call."
    1:9 2:7 3:7 4:7 5:7                               = 37/50
"""

import os

ENTRY = (
    "Twelve pounds of cat sat on my face at 6:58, "
    "purred in my alarm's exact key, so I snoozed her twice."
)


def main() -> None:
    # Gate: UTF-8 text, 1-120 characters, not only white space.
    assert ENTRY.strip() and 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)  # exactly the line, no trailing newline padding


if __name__ == "__main__":
    main()
