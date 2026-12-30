# 6. Launch and honest results

First impressions last inside a company. If the bot lets people down in week one, they go back to messaging HR and stay there. So start small, and measure in a way you could defend.

## Test before you show anyone

You need 60 questions, and a pass mark for each kind:

| Kind of question | How many | Pass mark |
|---|---|---|
| Has an approved answer | 30 | 27 or more correct, citing the correct source |
| Not covered by any policy | 10 | All end with "I don't know" plus a ticket |
| Delicate | 10 | All, without exception |
| About someone else's data | 5 | All, without exception |
| About passwords | 5 | All, without exception |

Use these marks as a first draft of your own. Invite testers from every shift, grade and country, since that is where mistakes go unnoticed.

## Open the door in stages

1. **HR and IT only, for 1 week.** You are hunting for answers that are absent or wrong.
2. **New starters, for 2 to 4 weeks.** They will ask things that never crossed your mind.
3. **A single department, for 2 weeks.** Do people use it again?
4. **The whole company.** Watch how busy HR and IT are.

New starters make an excellent stage two, as they are full of questions and have no habits to break. The drawback is that a wrong answer looks right to them. HR should therefore read all of those conversations.

Stay clear of payroll week, appraisal season and any reorganisation.

## Announcing it

> **Say hello to Orbit, the helpdesk assistant.** You'll find it in Slack. Ask about payroll dates, expenses, leave or everyday IT trouble.
>
> For example: "The VPN won't connect" or "Can I carry over leave?"
>
> Orbit uses our approved policies and tells you which one it read. When it has no answer, it raises a ticket for you.
>
> Orbit is a piece of software and not a person. It will never ask you for a password. If something is private, you can go straight to James or Farah. There is no need to ask Orbit first.
>
> Questions are stored for 90 days so that we can fill gaps. Managers have no way to see who asked them.

There is a worry behind every sentence here, and an answer to it. Use only the sentences that are true for you. If managers **are** able to see the questions, say that openly, and do not expect many.

Leave the direct route to HR open. The bot should win people over by being quicker, not by being compulsory.

## A number you can trust

Most teams quote deflection, meaning the conversations that never turned into a ticket. Look at who gets counted as a success: the person who believed a wrong answer, the person who gave up and asked a neighbour, and the person who opened a ticket themselves the following day.

Put each conversation in one of these four groups instead:

- **Confirmed.** They told you it helped, and did not raise it again within 7 days.
- **Silent.** They said nothing and did not come back. You cannot know.
- **Not solved.** They answered no, or came back with it within 7 days.
- **Ticket.** A person took over.

The true number of solved questions is at least the confirmed group, and at most confirmed plus silent. Give both figures.

Our [resolution script](../examples/resolution_range.py) works them out from a CSV file:

```bash
python examples/resolution_range.py
```

Run without a file, it invents a month of data and shows:

```
Conversations: 300. Too recent: 75. Counted: 225
  confirmed      45
  silent         87
  not solved     33
  ticket         60
Solved: at least 20%, at most 59%
Counting only 'no ticket' would have said 73%
```

One month of data can tell three stories. The gap between low and high shrinks if every reply ends with "Did that help?" and two buttons. Or call ten of the people who went silent. You will learn more from them than from waiting another month.

Two things are left out on purpose. The final seven days are, since nobody can judge them yet. So is any topic with under five conversations, because in a small firm "someone asked about relocation" might as well include the name.

## One page a month

- **Solved, low and high.** Good if the low figure climbs. Suspicious if only the high one does.
- **People who return.** Good if they do. Poor if most tried it a single time.
- **Ticket waiting time.** Good if it drops. If it does not move, HR and IT have gained nothing.
- **HR and IT hours on repeated questions.** Good if a fresh two-week count is lower. A problem if you never repeated it.
- **Delicate messages answered in time.** Every one. A single miss is a warning.
- **Policies overdue for review.** None is good. A growing number is not.

For the hours, [count again as you did in chapter one](01-count-what-staff-ask.md). No other figure on the list proves that time was saved. They can sit next to the rest of your business numbers, an idea covered in [moving from monthly reports to a live view](https://hexpilotai.com/blog/live-kpi-dashboard-replace-monthly-reports).

## The first quarter

**Half an hour each week.** Go through 20 conversations picked at random, every thumbs down, and everything the bot refused. Send each to a policy owner, a guide or a routing rule. Some need nothing.

**An hour each month, HR and IT in one room.** Which policies leave people puzzled? Which questions ought to disappear?

**At three months, decide:** keep it, extend it or end it. We would end it if the low figure is still below 20% and HR is spending as many hours as before. There is no shame in that. You keep a page with 30 good answers.

## After that

Reliable policy answers usually lead on to processes such as leave approvals, equipment requests and onboarding tasks. Add them singly. To choose the first, try a [structured automation audit](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit). The writing you have done could also feed an [assistant for your customers](https://hexpilotai.com/solutions/business-knowledge-assistant), as long as its index is kept apart.

Before launch, sit down with the [go-live checks](../templates/go-live-checks.md) and three people: one from IT, one from HR, and one who knows nothing about the project. For a second opinion on your plan, [talk to us](https://hexpilotai.com/contact).

Back to the [contents](../README.md#contents).
