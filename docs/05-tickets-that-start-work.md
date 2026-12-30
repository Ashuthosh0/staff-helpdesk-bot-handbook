# 5. Tickets that let work begin

A bot that cannot solve the problem still has one useful thing to do: describe it well. With "laptop broken", IT spends the day asking questions. With the right details, IT spends it on the repair.

## Ask for little

The login already gives you the person's name, team, office, manager and registered device. Fill those in. Few things irritate people more than typing their staff number into a system that knows it. Then ask only for what the job cannot start without.

- **Hardware.** Needed: which device, what is wrong, when it began, whether work has stopped, and what they tried. A photo helps.
- **Software.** Needed: the application, the exact error message, when it began, and whether work has stopped. A screenshot helps, as does knowing if others have the same trouble.
- **Access.** Needed: the system, the level, the reason and the approver. An end date helps.
- **Payroll.** Needed: the pay period and what seems wrong. A link to the payslip helps. Do not ask for the figures.
- **HR question.** Needed: the question itself, the country and the contract type. The policy they read helps.
- **Delicate.** Ask for nothing. Hand over to the person.

In the [triage script](../examples/triage_message.py), `still_needed` lists the gaps. Put them all in a single message:

> "I'm raising this with IT. Can you tell me when it began, and whether you're able to carry on working?"

No reply after ten minutes? Raise the ticket and show which details are absent. An incomplete ticket is better than one that never existed.

## Let facts decide the priority

To the person who has it, every problem is serious. So look at how many are affected, and whether they can work:

| How many people? | Just asking or requesting | Slowed down | Unable to work |
|---|---|---|---|
| One | Low | Normal | High |
| A whole team or site | Normal | High | Urgent |

Then fix a few cases by rule. A suspected phishing message, or a device that is lost or stolen, is urgent every time and goes to security. A payroll error is high if payday is two days away or less.

People may tell the bot that something is more urgent than it thinks. Record that. But typing the word "urgent" should not change the priority.

## An example worth copying

**This is hypothetical**

```
IT-2091  Computer cannot find headset               Priority: High
Who         Night shift agent, desk 14, Hyderabad (known from login)
Device      LT-204 on Windows 11 (known from inventory)
Fault       No headset in sound settings since 22:10 today
Effect      One person, who cannot take calls
Tried       Restart, a different USB port, another headset (fine on desk 15)
Best guess  The USB ports of LT-204
Guide       Steps 1 to 3 of Audio guide v3
Next reply  From IT, by 08:30
```

The "Tried" line does the most good, because nobody has to begin with "did you restart it?". Build it from the steps the bot actually sent and what the person answered. A model's summary is not reliable enough. And a guess must be called a guess.

## Pick the queue

Use a table of ticket types and locations. The model's opinion should not come into it. Every queue needs an owner and a deputy. Doubtful tickets go into a general queue, and somebody looks at that every hour. Count how many tickets are passed from one queue to another. If it is more than roughly 1 in 10, which is our own suggested limit, your table needs work.

Check for known incidents first. When 40 people report that email has stopped, do not create 40 tickets. Send every one of them the same note, "We're aware of this and will update you at 11:00," and add them to the update list.

## Say what comes next

| Leave out | Put in |
|---|---|
| "Your request has been logged" | The ticket number, the team, and when they will reply |
| Silence about the meantime | Something they can do while waiting |
| A link to yet another form | A way to add details |

Quote reply times from what the queue really achieves. If hardware takes two days, then the answer is two days. When a deadline is going to slip, warn the person in advance.

After the fix, go back to the same chat and ask: "IT has marked this as solved. Does it work now?" If the answer is no, the original ticket opens again and nothing is lost.

## Linking to the ticket tool

Freshservice, Jira Service Management and similar products let you create tickets through an API. Watch three things.

1. **Repeats.** Give each conversation a key and send it along. After a timeout, search for the ticket before you try to create it again. The word for this is idempotency, and the [glossary](https://hexpilotai.com/glossary) explains it.
2. **Outages.** If the tool is unavailable, hold the request in a queue of your own and tell the person. Never invent a ticket number.
3. **Privacy.** Ticket queues tend to have many readers. HR and payroll tickets need a restricted project, and notification emails should not carry the details.

Customer support teams do the same when they [escalate with a summary](https://hexpilotai.com/blog/ai-customer-support-agent-resolve-tickets).

## Learn from the pile

Once a month, go through the ten types of ticket you see most.

- **The same three steps fix it every time?** Turn them into a guide for the bot.
- **A routine change fixes it?** [Let a workflow make the change](https://hexpilotai.com/solutions/workflow-automation), after approval.
- **It is always one application or device?** Repair or replace that.
- **The reply is "it's in the policy"?** Then people cannot find the policy, or cannot understand it.
- **It keeps being reopened?** Ask what "solved" was taken to mean.

HR and IT will argue less if both look at one [dashboard showing waiting times and ticket types](https://hexpilotai.com/solutions/live-analytics-dashboard). It is only worth having if someone has time to act on what it shows.

Next: [launch and honest results](06-launch-and-honest-results.md).
