# 3. Privacy and delicate topics

Trust in an HR bot can vanish in one afternoon. All it takes is a colleague's salary on the wrong screen, or a chirpy link sent in reply to a report of harassment. Good intentions will not stop either one. Design will.

This chapter is general information, not legal advice. We checked its sources in December 2026.

## Know who is writing

The workplace login tells you: match the Slack or Teams account to the staff directory. Nothing a person types should count. "My manager told me to ask" gives them no extra rights.

Repeat the check with every question, because people move jobs, take leave and resign. When their email account closes, their bot access should end in that same step.

## Borrow the asker's rights

There are two ways to connect a bot to HR records.

- **One powerful account.** The bot can read everybody. A single mistake exposes the entire company.
- **The asker's identity.** The bot hands it over and the HR system decides. A mistake reveals only what that person was able to view anyway.

Pick the second if your HR system can do it. If it cannot, build a small service between them that takes a verified user ID and gives back that user's record alone. OWASP's advice matches: act [with the least access, in the context of the user](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).

As a starting point:

| Record | Employee | Line manager | HR | Anyone else |
|---|---|---|---|---|
| Salary and payslip | Yes, through a link | No | Yes | No |
| Leave balance | Yes | Only the dates | Yes | No |
| Reason for sickness | Yes | No | Yes, limited | No |
| Appraisal | Yes | For their own team | Yes | No |
| Guidance for managers | No | Yes | Yes | No |

You can see this as code in `can_view`, part of the [triage script](../examples/triage_message.py). Note the link for payslips. Chat windows end up on shared screens, so keep the figures out of them.

With documents, remove what the person may not see **before** the search runs. Doing it afterwards is too late, since a title can give the game away: "Redundancy plan, Leeds office". Microsoft sets out several approaches to [access control per document](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview).

## Take it out of the channel

Somebody posts "how many sick days have I taken?" for all to see. The bot writes "I've sent you a message" and gives the answer privately.

In Slack you can also show a message to just one person in a channel. That suits minor notes. But Slack [does not guarantee delivery, and the message is gone](https://docs.slack.dev/reference/methods/chat.postEphemeral/) once the session ends. If it matters, send a direct message.

## Subjects the bot hands over

Work through the [routing sheet](../templates/delicate-topics-routing.md) with HR. It should cover at least:

- Violence, discrimination, bullying and harassment
- Investigations, whistleblowing and grievances
- Mental health, disability, pregnancy and health in general
- Disciplinary matters, redundancy and dismissal
- Arguments about pay (asking for payroll dates is fine)
- Family crisis and bereavement
- Questions about any other named person

The [script](../examples/triage_message.py) looks for these **before** any language model gets the text:

```bash
python examples/triage_message.py "my manager keeps bullying me"
```

Choosing the right contact is half of it. The other half is tone.

| Avoid | Prefer |
|---|---|
| "I see you're reporting harassment." | "A person can help you best with this. Farah in HR is there for a private message." |
| A shared inbox and nothing more | A name, plus another in case the first person is part of the problem |
| A promise of complete confidentiality | A clear statement of what was shared and what was not |
| Starting a formal case unasked | Leaving the next step to them |

Why no promise of secrecy? Because HR may be obliged to act on something it hears. Get the exact wording from your adviser.

People must run any formal process. For UK employers, the Acas position is that they should [respond to a problem even if it was raised informally](https://www.acas.org.uk/grievance-procedure-step-by-step). For US employers, the EEOC encourages [prompt action and a complaint process that works](https://www.eeoc.gov/harassment). Try explaining to anyone that a complaint sat unread in a bot's log. Test every delicate route until you know somebody answers, weekends included.

## When a life may be at risk

Use one fixed reply. People write it, people approve it, and it carries the local emergency numbers for every country in which you employ staff. A model has no part in it. If you have a trained person, alert them. The reply must state whether anyone is being alerted, and must be equally clear if nobody is. No one should be left waiting for help that has not been called.

## Word lists have holes

Take "He won't stop messaging me at night". Not one word there would trip an alarm. That is why you need three layers:

1. A generous word list for every language spoken by your staff.
2. A single question to the model: "Could this involve one of these topics?" Yes or unsure both lead to a person.
3. A line that never goes away, below every reply: "Talk to someone in private: [link]".

The list will stop innocent messages as well. In our script, "What is the bereavement leave policy?" is sent to HR. Make this easier on people by including a link to all policies in the private reply. Then they can read what they need and explain nothing.

## What goes in the log

- **Record:** the topic, the time, the outcome, the policy version, and which rule passed the message to a person.
- **Leave out of the ordinary log:** the text of delicate messages, passwords and codes. Leave names out of reports.

Let staff know what you store, for how long, and who has access. The law in the EU and UK expects you to give [this information at the start](https://gdpr-info.eu/art-13-gdpr/), provides [special protection for health data](https://gdpr-info.eu/art-9-gdpr/), and may call for an [impact assessment](https://gdpr-info.eu/art-35-gdpr/) when processing is risky. If you have staff in India, read our [DPDP Act summary](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp). In some countries you are also expected to consult employee representatives. Raise it early.

Suppose a manager could look up who had asked about notice periods. Nobody would use the bot again, and who could blame them?

Bots that serve customers raise similar issues: [how much to remember about a returning caller](https://hexpilotai.com/blog/ai-voice-agent-memory-returning-callers), for example, or [contracts under HIPAA](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics) for health providers in the US.

Next: [safe help with passwords and access](04-safe-help-with-access.md).
