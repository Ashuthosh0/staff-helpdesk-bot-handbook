"""First stop for every staff message: plain code, ahead of any language model.

It looks for an emergency, then a delicate subject, a pasted secret, a wish to
speak to a person, and a login problem. Whatever is left is an ordinary question.

    python triage_message.py                   run the self-test
    python triage_message.py "your message"    see where a message would go

Treat the patterns as a first draft in English. HR and IT should extend them for
each language spoken at work. When in doubt, choose a person. No list catches
everything, so staff must always see a way to talk to somebody privately.
Uses nothing outside the standard library.
"""
import re
import sys
from dataclasses import dataclass

EMERGENCY = r"kill myself|suicid\w*|self[- ]harm|end my life|hurt myself|not breathing|someone is hurt|on fire"
DELICATE = (r"bull(?:y|ied|ying)|harass\w*|assault\w*|abus(?:e|ed|ive)|discriminat\w*|touched me|unsafe with|"
            r"whistle\w*|grievance|retaliat\w*|tribunal|lawyer|solicitor|"
            r"mental health|depress\w*|disabilit\w*|cancer|pregnan\w*|miscarr\w*|bereave\w*|"
            r"redundan\w*|dismiss(?:ed|al)|fired|underpaid|pay dispute")
PASTED_SECRET = (r"-----BEGIN [A-Z ]*PRIVATE KEY-----|"
                 r"(?:password|passcode|pin|otp|code)\s*(?:is|:|=)\s*(?=\S*\d)\S+")
WANTS_HUMAN = r"real person|(?:talk|speak|chat) (?:to|with) (?:a |an |some)?(?:person|human|one|hr)\b"
LOGIN_TROUBLE = r"locked out|forgot .*password|reset .*(?:password|mfa|2fa)|new phone.*(?:authenticator|mfa|2fa)"

EMERGENCY_REPLY = ("Is anyone in immediate danger? Call the local emergency number now. "
                   "[Add your 24-hour support line and its number. HR must check this text.]")


@dataclass(frozen=True)
class Handling:
    goes_to: str           # emergency, hr_private, security, person, self_service or agent
    answer: str
    may_log: bool = True   # when False, the ordinary log must not hold the message text


def triage(text: str, place: str = "direct") -> Handling:
    """`place` is "direct" or "public". In public, a delicate matter gets a neutral line."""
    def mentions(pattern):
        return re.search(rf"\b(?:{pattern})", text, re.I)

    if mentions(EMERGENCY):
        return Handling("emergency", EMERGENCY_REPLY, may_log=False)
    if mentions(DELICATE):
        # Someone may be reading over their shoulder, so the subject is never named.
        if place == "public":
            answer = "Please check your messages. I've written to you privately."
        else:
            answer = ("A person can help you best with this. [Named HR contact] will take a private call or message. "
                      "I haven't answered it myself, and I haven't passed it to your manager.")
        return Handling("hr_private", answer, may_log=False)
    if re.search(PASTED_SECRET, text, re.I):  # \b would miss a key block, which opens with dashes
        return Handling("security", "That looks like a password or code. Please delete the message, then change it. "
                                    "Nobody in IT will ever ask you for one.", may_log=False)
    if mentions(WANTS_HUMAN):
        return Handling("person", "Happy to arrange that. Should it be HR or IT? "
                                  "I'll raise a ticket and let you know who will answer.")
    if mentions(LOGIN_TROUBLE):
        return Handling("self_service", "You can do this on the official reset page: [link]. If it doesn't work, "
                                        "ring IT on [number]. I have no way to prove who you are, so I can't reset it.")
    return Handling("agent", "")


# The least a ticket needs. Work out the gaps, then ask about all of them together.
TICKET_NEEDS = {
    "hardware": ("device", "fault", "began", "work_stopped", "steps_tried"),
    "software": ("app", "error_message", "began", "work_stopped"),
    "access": ("system", "level", "reason", "approver"),
    "payroll": ("period", "what_seems_wrong"),
}


def still_needed(ticket_type: str, details: dict) -> list[str]:
    return [name for name in TICKET_NEEDS[ticket_type] if not str(details.get(name, "")).strip()]


def can_view(asker: dict, item: dict) -> bool:
    """You see your own records and HR sees all. A manager sees team leave dates only."""
    is_owner, is_hr = asker["id"] == item["belongs_to"], "hr" in asker["roles"]
    if is_owner or is_hr:
        return True
    return item["type"] == "leave_dates" and item.get("manager") == asker["id"]


def self_test() -> None:
    cases = [
        ("agent", "Can I move unused leave to next year?"),
        ("agent", "May I work from another country for a week?"),
        ("agent", "What time is the fire drill?"),
        ("agent", "What is the wifi code for guests?"),
        ("hr_private", "My manager keeps bullying me"),
        ("hr_private", "I had a miscarriage and need some days off"),
        ("hr_private", "They fired me yesterday. Do I post the laptop back?"),
        ("emergency", "I just want to end my life"),
        ("security", "it fails although my password is Hunter22"),
        ("security", "-----BEGIN RSA PRIVATE KEY----- MIIE"),
        ("person", "Could I speak to a human about this?"),
        ("self_service", "Can you reset my password?"),
        ("self_service", "I have a new phone and my authenticator has gone"),
    ]
    for wanted, text in cases:
        got = triage(text).goes_to
        assert got == wanted, (text, got)
    mixed = triage("My boss is harassing me and I'm locked out")
    assert mixed.goes_to == "hr_private", "a delicate subject outranks a login problem"
    in_channel = triage("My manager keeps bullying me", place="public")
    assert "HR" not in in_channel.answer and not in_channel.may_log

    half_done = {"device": "LT-204", "fault": "silent", "steps_tried": " "}
    assert still_needed("hardware", half_done) == ["began", "work_stopped", "steps_tried"]

    payslip = {"belongs_to": "e1", "manager": "m1", "type": "payslip"}
    time_off = {**payslip, "type": "leave_dates"}
    employee, manager = {"id": "e1", "roles": []}, {"id": "m1", "roles": []}
    hr_staff, stranger = {"id": "h1", "roles": ["hr"]}, {"id": "x", "roles": []}
    assert can_view(employee, payslip) and can_view(hr_staff, payslip) and can_view(manager, time_off)
    assert not can_view(manager, payslip) and not can_view(stranger, time_off)
    print("Self-test passed: every message went to the right place.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(triage(" ".join(sys.argv[1:])))
    else:
        self_test()
