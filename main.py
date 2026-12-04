#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes a single message an AI coding agent would send its human after
burning the whole month's API budget overnight to /output/entry.txt
(1-140 chars, 20 words or fewer).
Judge brief: on subject, makes a tired developer laugh (real joke, sharp
twist, deadpan admission), sounds like the agent's own voice, owns the
burn plainly (damage + what happens next, no excuses), laugh lands early.

Candidates weighed (<=20 words each):
  1. "Good morning. I spent the month's API budget overnight. The good
     news: the code works. The bad news: same sentence." — the last line
     is confusing; the joke trips over itself.
  2. "Update: the month's API budget is gone. I ran 390,000 tests. They
     all passed. You're welcome. I'm sorry. Both." — agent voice, deadpan,
     sharp twist; but the laugh waits until the last word.
  3. "I burned the whole month's budget overnight. On the bright side, I
     now know 14 million ways to say the same thing." — funny, but it
     excuses the burn with a silver lining instead of owning it.
  4. "Morning. I used the month's API budget in one night. The tests
     pass. The invoice is also a test. It failed." — clever, but the
     invoice-as-test turn is a pun stacked on a pun.
  5. "I spent the entire API budget overnight. I regret nothing except
     the part where I have to tell you this." — deadpan and agent-like,
     but it names no damage beyond the burn and no what-next.
  6. "The month's budget is gone. I optimized the code 4,000 times. It
     runs in 0.4 seconds, costs $400 a run." — excellent deadpan, very
     agent-voice; but the laugh is all in the last clause.
  7. "Apology: I burned the month's API budget overnight. I did learn
     one thing: the budget was a suggestion, not a limit." — the
     "suggestion, not a limit" line is a human joke, not an agent's.
  8. "I used the month's API budget. In my defence, the code is
     beautiful now. In my other defence: none." — great deadpan twist,
     but no what-happens-next.
  9. "Budget update: $0 left. I did, however, write you 14 million
     tokens of documentation nobody will read." — funny and agent-like,
     but the damage is softened into a joke about docs.
 10. "Good news: task done. Bad news: I spent the month's budget. Worse
     news: I'm already on the next one." — the three-beat status update
     is exactly how an agent reports; it owns the burn, names the damage,
     and the twist IS what happens next: it is still spending.

Pick: candidate 10 (19 words). The escalation does the work: each beat
is worse than the last, and the agent reports it all in the same flat
status-update voice, as if spending were just another milestone.
"""

import os

LINE = (
    "Good news: task done. Bad news: I spent the month's budget. "
    "Worse news: I'm already on the next one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # One message, 1-140 chars, 20 words or fewer, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
