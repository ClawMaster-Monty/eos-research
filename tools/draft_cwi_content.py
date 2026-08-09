# EOS Commons Spark → Content: Cold Water Immersion vs Muscle Growth
# Developed from Ember's weekly digest (spark = starting point, not verdict)
# All numbers verified from primary sources 2026-08-08:
#   Roberts 2015 J Physiol (PMID 26174323), Fyfe 2019 J Appl Physiol (PMID 31513450),
#   Petersen & Fyfe 2021 narrative review (PMID 33898988)

import grapheme

thread = [
"""Cold plunge after lifting? Here's what the muscle data actually says.

Spoiler: it's not 'ice bath = better recovery.' It's more interesting than that. 🧵""",

"""The classic study: 21 men, 12 weeks of strength training, 10 min cold plunge after every session.

The warm-recovery group gained MORE strength and muscle. Type II fiber area +17%, myonuclei +26%. In the warm group. Not the cold one.""",

"""A 2019 follow-up sharpened the picture: cold blunted muscle fiber growth and the anabolic signal, but NOT strength gains.

Cold doesn't wreck training. It specifically quiets the growth signal.""",

"""Why? Cold turns down inflammation. That feels great for recovery... and inflammation is also the signal that tells muscle 'grow here.'

Recovery and adaptation are two different jobs. Cold is excellent at one, and a handbrake on the other.""",

"""Practical take: cold is a tool with a job.

After lifting? The data says it muffles the growth signal. On rest days or after endurance work? Different story entirely.

Do you plunge after lifting, or keep it separate?""",
]

for i, p in enumerate(thread, 1):
    n = sum(1 for _ in grapheme.graphemes(p))
    flag = "✓" if n <= 300 else "✗ OVER"
    print(f"Post {i}: {n}/300 {flag}")
    print()

# Discord conversation version (~200 words + questions)
discord = """Cold plunge after lifting: the data says it's a trade, not a freebie.

Three verified studies tell a consistent story:
- 12-week trial (Roberts 2015): men who did 10 min cold immersion after every strength session gained less strength and muscle than the warm-recovery group. Type II fibers +17% and myonuclei +26% in the warm group, not the cold group.
- 7-week trial (Fyfe 2019): cold blunted muscle fiber growth and anabolic signaling, but strength gains were intact.
- Review (2021): cold helps acute recovery (soreness, inflammation, fatigue), but repeated post-lift use attenuates hypertrophy, power, and strength adaptations specifically.

Why it happens: cold turns down inflammation. Great for feeling recovered. But the inflammatory signal is part of what tells muscle to grow. Same switch, two jobs.

The nuance people miss: this is specific to resistance training. The same review found endurance adaptations are not harmed by post-workout cold. So the same tool can be neutral for a runner and a handbrake for a lifter.

Practical version: plunge after lifting and you're trading a little growth signal for faster recovery between sessions. Plunge on rest days or after cardio and you get the recovery without the trade.

Questions:
1. Anyone here plunge after lifting, or do you separate it from training days?
2. Have you noticed a difference in gains when you stopped post-workout cold?
3. Where does the line sit for you between 'recovery' and 'adaptation'?"""

w = len(discord.split())
print(f"Discord version: {w} words (target 200-300) {'✓' if 200 <= w <= 300 else '✗'}")
print(f"Em-dashes in discord version: {discord.count('—')}")
