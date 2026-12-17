import os

ENTRY = """COLD EMAIL FORMULA: replace every [bracket], then send.

SUBJECT (pick one)
1. idea for [Company]'s [process]
2. [First name], saw [trigger]
3. 2-min [process] teardown?
4. how [peer company] fixed [pain]
5. [outcome] without [usual cost]?

EMAIL
Hi [First name],

Saw [Company] [trigger: e.g. hired 3 reps, launched X, expanded to Y]. That usually makes [pain: e.g. slow handoffs] bite before [milestone], costing [metric: hours, replies or revenue].

[Product] helps [type of team] [outcome] without [usual cost or hassle]. [Peer company] reached [specific result] in [timeframe].

Want me to send a 2-minute example mapped to [Company]'s [process]? Reply "send" and I will send it. No call, no deck.

Thanks,
[Your name], [role]

FOLLOW-UP (day 3, reply in same thread)
Hi [First name], quick bump. If [pain] is not a priority now, reply "later" and I will close the loop. If it is, reply "send" and I will share that 2-minute [Company] example today."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
