#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Draft candidates (judged for specificity, relatability, and punch):
1. "Fifth snooze. Last night you set me like a new person. That person is
   gone. The floor is cold and your meeting starts in 11 minutes."
   -> Specific (last-night promise, cold floor, meeting) but a bit long
      and the joke lands early, then trails off.
2. "I have texted you five times. Your blanket is not a personality.
   Your 9am meeting is already judging you."
   -> Good voice, but "not a personality" is a familiar internet phrase.
3. "You promised last night you'd be up at six. It's 7:40. I'm an alarm
   clock, not your accomplice."
   -> Clean and relatable; "accomplice" is nice, but no physical detail.
4. "Snooze five: the cold floor is waiting, your coffee isn't made, and
   'five more minutes' has cost you your shower."
   -> Very specific consequences, reads more like a list than a text.
5. "Congratulations, you've negotiated with a clock five times and lost
   45 minutes. The meeting won."
   -> Punchy, but negotiating-with-a-clock is a well-worn gag.
6. "I'm not mad, I'm just a clock watching you choose the blanket over
   the job that pays for the blanket."
   -> Strongest structure: disappointed-parent voice plus a circular
      blanket/job punchline. Needs "fifth snooze" up front for the brief.
7. "Last night: 'I'll be a morning person.' This morning: fifth snooze,
   no shower, meeting in 9 minutes. Growth."
   -> Relatable contrast, but "Growth." is a stock sarcastic closer.
8. "You hit snooze five times, so I'll say it plainly: cold floor, late
   bus, boss already typing 'where are you?'"
   -> Vivid, though the list format is less quotable.
9. "Five snoozes. Your blanket has custody of you now, and your 9am
   meeting has started without its main character."
   -> "Custody" is funny; "main character" dates it.
10. "I rang, you bargained, the blanket won. Get up - the floor is cold
    but unemployment is colder."
    -> Tight, but the unemployment line is harsher than the brief wants.

Winner: candidate 6, sharpened with the fifth-snooze framing. It sounds
like a text from a disappointed clock, names the exact thing keeping you
in bed (the blanket), and the final repetition is the punchline.
"""

import os

LINE = (
    "Fifth snooze. I'm not mad, I'm just a clock watching you choose "
    "the blanket over the job that pays for the blanket."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
