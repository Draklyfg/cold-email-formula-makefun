import os

ENTRY = """Subject lines (pick one, under 5 words):
1. [Company] + [specific trigger]?
2. Quick idea for [pain]
3. Saw [specific trigger] — one thought
4. [Name], worth a look?

Hi [Name],

Saw [specific trigger: hiring 3 reps / launching X / opening Y] at [Company]. At that stage, [pain: e.g. reps lose hours to manual follow-up] usually gets worse, not better.

We help [similar company type: e.g. 20-person SaaS teams] get [result: e.g. 30% more replies in 60 days] by [how, 5 words max: e.g. auto-sorting every inbound lead]. [Proof: e.g. [Peer company] saw it in week two.]

Worth a 15-min look [time: e.g. Thu 10:30 or Fri 14:00]? I'll bring one idea mapped to [Company], not a deck. Not relevant? Reply "no" and I'll close the loop.

[Your name]
[Role], [Your company]

---
Follow-up (day 3, same thread):
Hi [Name] — floating this up once. If [pain] is not a priority, say so and I'll drop it. If it is, want the 2-line version of how [peer company] handled it, no call needed?"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
