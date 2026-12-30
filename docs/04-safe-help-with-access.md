# 4. Safe help with passwords and access

Resets are simple, boring and constant, so everyone wants to automate them first. Attackers like them for another reason. If your helpdesk will reset an account for any convincing voice, that is a way in, and it makes no difference whether a human or a bot is listening.

When retailers were attacked, the UK's National Cyber Security Centre told organisations to [look again at how the helpdesk confirms identity](https://www.ncsc.gov.uk/blog-post/incidents-impacting-retailers) before it resets a password. Accounts with extra privileges matter most.

## One rule

**A credential never passes through the bot. It cannot reset one, show one or accept one. It sends people to the system that is able to confirm who they are.**

- **"I forgot my password."** The bot gives the official reset link. It does not do the reset.
- **"I'm locked out."** It gives the link, followed by the IT phone number. It does not unlock anything.
- **"New phone, lost my authenticator."** It sends the person to IT for an identity check. It does not add or remove a second factor.
- **"What's the password for the shared account?"** It links to the password manager. It does not paste the password.
- **"My password is..."** It tells them to delete the message and change the password. It does not keep or repeat it.

Be most careful with the lost authenticator. An account belongs to whoever holds its second factor.

Think about logic too. A person who can message the bot from their own Slack account is, by definition, signed in. A person shut out of everything cannot do that. When the plea comes from a colleague's account, from WhatsApp or from a personal phone, it is just the sort that deserves a tougher check.

## Let people help themselves, securely

Your identity system probably has a reset page that demands proof. In Microsoft Entra, for instance, administrators can ask for [one method or two, and have the user told after a change](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sspr-howitworks). Choose two, which is safer.

Then hold your own process up against the [OWASP advice on forgotten passwords](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html):

- [ ] Someone testing random accounts cannot tell from the reply which ones exist
- [ ] A reset link expires, and cannot be used a second time
- [ ] There is a cap on attempts
- [ ] Every change is reported to the person over a channel they had before
- [ ] Security questions are never the sole proof

What takes effort is **enrolment**. If a colleague never registered a second method, self-service is no help on Monday morning. Make it a first-day task, and let the bot nudge new starters during week one.

[NIST's present guidance](https://pages.nist.gov/800-63-4/sp800-63b.html) has two more points that shorten the queue or protect people: do not make everyone change passwords on a schedule when nothing suggests a compromise, and always tell a person that their account has been recovered. Before you alter your rules, check the contracts and industry standards that bind you.

## Checking identity by hand

Sometimes self-service will not work, and a person has to decide. Give them written steps, and the authority to refuse.

| How strong? | Method |
|---|---|
| Weak | Manager's name, staff number or date of birth. Anyone can find these |
| Weak | The number the call comes from. It can be faked |
| Useful | A video call checked against the ID photo, though video can be faked as well |
| Better | IT rings the number that the HR record already holds |
| Better | IT finds the manager in the directory and gets a confirmation |
| Strongest | Face to face, with ID |

An ordinary account needs two of the "better" checks together. Executives, finance and administrators must come in person, or have two senior people approve. The more urgent it sounds, the slower you should go. "My flight is boarding and the board is waiting" is an old trick.

If the request includes a phone number or address to use, ignore it.

## Requests for access

Here the bot is on safer ground. Someone wants the finance folder, and the bot's part is to gather facts. The decision is made elsewhere.

1. Ask which system, what level, why, and until when.
2. Look up the approver in **your own list of system owners**. Do not ask the requester who it is.
3. Show those facts to the approver, with a button.
4. If the answer is yes, a workflow puts the person in the right group.
5. Record the requester, the approver, the time and the end date.

Keep trouble away with a few firm limits:

- Silence is a no. Chase the approver, and never let a timer grant access.
- You cannot approve yourself.
- Administrator rights are not available this way.
- Every grant expires unless someone decides otherwise. Send a reminder ahead of the date.
- Refuse "give me what Priya has". Priya has been gathering permissions for eight years.

At heart this is a [workflow with an approval in the middle](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste). Only a small piece of it needs a language model. For those who host their own tools, our [beginner's workflow in n8n](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow) introduces the parts.

## When someone pastes a secret

Sooner or later a key, code or password will appear in the chat. Our [triage script](../examples/triage_message.py) recognises simple patterns. It replies with a warning and flags the text so that it is not logged. Some will slip past, so also:

- Keep these messages away from your model supplier.
- Ask the sender to delete the message, since the chat system stores its own history.
- Get the credential replaced. Deleting it is not enough.

## Guard the bot as well

- **Forged requests to your endpoint.** Verify the platform's signature. Slack signs all its requests and advises rejecting those [over five minutes old](https://docs.slack.dev/authentication/verifying-requests-from-slack/).
- **One event, processed twice.** Slack wants an answer [inside three seconds, or it tries again](https://docs.slack.dev/apis/events-api/). Save the `event_id`, respond, and do the work afterwards.
- **A stolen token.** Grant as few permissions as possible, and know how you would replace it.
- **Commands buried in a ticket or document.** Give the bot no powerful tools, and let people approve changes.
- **An impostor bot with a similar name.** Tell staff precisely what yours is called, and that it will never request a password.

Put that last point in your launch announcement. It helps people recognise the fake.

Hold every supplier who plugs into your systems to these standards, us included. Before saying yes to an [automation project](https://hexpilotai.com/process), request a list of permissions with a reason for each.

Next: [tickets that let work begin](05-tickets-that-start-work.md).
