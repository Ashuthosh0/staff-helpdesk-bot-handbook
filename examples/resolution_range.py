"""How many staff questions did the helpdesk bot solve? Gives a low and a high figure.

    python resolution_range.py               uses an invented month
    python resolution_range.py chats.csv     uses your data

The CSV needs these columns:
    asked_at   YYYY-MM-DDTHH:MM
    who        a made-up code for the person, never a name
    topic
    result     answered, or ticket
    helped     yes, no, or left blank
Include tickets that people opened with HR or IT themselves, giving them the
result "ticket". Otherwise anyone who abandoned the bot is invisible.
"""
import csv
import random
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta

REPEAT_WITHIN = timedelta(days=7)
SMALLEST_TOPIC = 5  # below this, a topic could point to a particular person


def sort_chats(chats: list[dict], log_ends: datetime) -> list[tuple[str, str]]:
    """Give each chat a group. The result is a list of (topic, group)."""
    times = defaultdict(list)
    for chat in chats:
        times[chat["who"], chat["topic"]].append(datetime.fromisoformat(chat["asked_at"]))
    sorted_chats = []
    for chat in chats:
        asked = datetime.fromisoformat(chat["asked_at"])
        deadline = asked + REPEAT_WITHIN
        came_back = any(asked < other <= deadline for other in times[chat["who"], chat["topic"]])
        if deadline > log_ends:
            # The final week is dropped whole. Its failures are already visible
            # but its successes are not, so using it would be unfair to the bot.
            group = "too recent"
        elif chat["result"] == "ticket":
            group = "ticket"
        elif came_back or chat["helped"] == "no":
            group = "not solved"
        else:
            # Neither a yes nor a return visit leaves us with no evidence at all.
            group = "confirmed" if chat["helped"] == "yes" else "silent"
        sorted_chats.append((chat["topic"], group))
    return sorted_chats


def print_summary(chats: list[dict]) -> None:
    log_ends = max(datetime.fromisoformat(chat["asked_at"]) for chat in chats)
    sorted_chats = sort_chats(chats, log_ends)
    tally = Counter(group for _, group in sorted_chats)
    counted = len(sorted_chats) - tally["too recent"]
    print(f"Conversations: {len(sorted_chats)}. Too recent: {tally['too recent']}. Counted: {counted}")
    for group in ("confirmed", "silent", "not solved", "ticket"):
        print(f"  {group:<12}{tally[group]:>5}")
    if counted == 0:
        print("Everything is too recent. Try again next week.")
        return
    at_least = tally["confirmed"] / counted
    at_most = (tally["confirmed"] + tally["silent"]) / counted
    flattering = 1 - sum(chat["result"] == "ticket" for chat in chats) / len(chats)
    print(f"Solved: at least {at_least:.0%}, at most {at_most:.0%}")
    print(f"Counting only 'no ticket' would have said {flattering:.0%}")

    per_topic = defaultdict(Counter)
    for topic, group in sorted_chats:
        per_topic[topic][group] += 1
    print(f"\n{'Subject':<16}{'Counted':>8}{'Unsolved or ticket':>21}")
    withheld = 0
    for topic, groups in sorted(per_topic.items()):
        size = sum(groups.values()) - groups["too recent"]
        if size < SMALLEST_TOPIC:
            withheld += 1
        else:
            print(f"{topic:<16}{size:>8}{groups['not solved'] + groups['ticket']:>21}")
    if withheld:
        print(f"(Not shown: {withheld} subject(s) with under {SMALLEST_TOPIC} conversations)")


def invented_month() -> list[dict]:
    dice, chats, first = random.Random(4), [], datetime(2026, 11, 1, 9)
    subjects, weights = ["leave", "expenses", "payroll dates", "vpn", "relocation"], [35, 25, 20, 19, 1]
    for _ in range(300):
        asked = first + timedelta(minutes=dice.randrange(30 * 24 * 60))
        who = f"p{dice.randrange(120)}"
        topic = dice.choices(subjects, weights)[0]
        result = dice.choices(["answered", "ticket"], [75, 25])[0]
        helped = dice.choices(["yes", "no", ""], [35, 10, 55])[0] if result == "answered" else ""
        chats.append({"asked_at": asked.isoformat(timespec="minutes"), "who": who, "topic": topic,
                      "result": result, "helped": helped})
    return chats


def self_test() -> None:
    def chat(day, who="a", helped="", result="answered"):
        return {"asked_at": f"2026-11-{day:02}T10:00", "who": who, "topic": "vpn", "result": result, "helped": helped}

    chats = [chat(1, helped="yes"), chat(3, result="ticket"), chat(1, "b", "yes"),
             chat(2, "c"), chat(28, "d", "yes"), chat(30, "e", result="ticket")]
    groups = [group for _, group in sort_chats(chats, datetime(2026, 11, 30, 10))]
    assert groups == ["not solved", "ticket", "confirmed", "silent", "too recent", "too recent"], groups


if __name__ == "__main__":
    self_test()
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8", newline="") as source:
            print_summary(list(csv.DictReader(source)))
    else:
        print("You gave no file, so here is an invented month.\n")
        print_summary(invented_month())
