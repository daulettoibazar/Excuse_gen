import random

excuses = [
    "I was on time, but at the wrong place.",
    "My cat fell asleep on my lap and I didn’t have the heart to move.",
    "I put it on my calendar as an all-day event and spent all day preparing.",
    "I got stuck behind a very ambitious duck.",
    "I was helping my neighbor find his dog. We found him at my house.",
    "I set my alarm for 7. Apparently I had to specify which one.",
    "I took a shortcut I remembered from a dream.",
]


def get_excuse(ind: int) -> str:
    if 0 <= ind < len(excuses):
        return excuses[ind]
    return "No excuse found"


def generate_excuse(previous: str = "") -> str:
    if not excuses:
        return "No excuse found"
    choices = [i for i, text in enumerate(excuses) if text != previous]
    return get_excuse(random.choice(choices or range(len(excuses))))
