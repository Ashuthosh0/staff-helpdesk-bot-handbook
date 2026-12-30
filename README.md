# Staff Helpdesk Bot Handbook: an Internal HR and IT Assistant That Knows Its Limits

"How do I claim expenses?" "Can you unlock my account?" If your HR and IT people hear these every week, a bot in Slack, Microsoft Teams or WhatsApp can take some of the weight and hand over the rest.

Getting it to talk is the easy part. This handbook spends more time on keeping it from doing harm: inventing a policy, showing one person's pay to another, resetting a password for an impostor, or making small talk about harassment. HR leads, IT leads and whoever has to build the thing will all find their part here.

It is kept up to date by [HexPilot AI](https://hexpilotai.com). Building [employee helpdesk assistants](https://hexpilotai.com/solutions/employee-helpdesk-agent) is one of our services.

## Do you need one?

Say yes to all three before you go further:

- **Repetition.** Count for two weeks. Do 20 or 30 questions account for most of the work?
- **Written answers.** Do they exist already, or has someone agreed to write them?
- **An agreed boundary.** Have HR and IT settled which subjects a person must always handle?

With 30 employees, you can normally manage with one well-written pinned page and a shared inbox. And where two policies disagree, sort that out before anything else, or the bot will pass on the muddle at greater speed.

## Contents

| Chapter | What you will settle |
|---|---|
| 1. [Counting what staff ask](docs/01-count-what-staff-ask.md) | Which questions come in, and which fix is worth most |
| 2. [Policies and the people who own them](docs/02-policies-and-who-owns-them.md) | A single right answer for every topic |
| 3. [Privacy and delicate topics](docs/03-privacy-and-delicate-topics.md) | Who can see which records, and when a human takes over |
| 4. [Safe help with passwords and access](docs/04-safe-help-with-access.md) | IT support that does not let attackers in |
| 5. [Tickets that let work begin](docs/05-tickets-that-start-work.md) | The details a ticket carries, and which queue gets it |
| 6. [Launch and honest results](docs/06-launch-and-honest-results.md) | A careful start, and proof that it helps |

### Ready-made files

- [staff-question-log.csv](templates/staff-question-log.csv): record two weeks of questions here. Example rows included.
- [policy-page-layout.md](templates/policy-page-layout.md): a policy format that works for staff and for software.
- [delicate-topics-routing.md](templates/delicate-topics-routing.md): HR fills in the subjects, the contacts and the approved replies.
- [go-live-checks.md](templates/go-live-checks.md): nobody uses the bot until this is fully ticked.
- [triage_message.py](examples/triage_message.py): directs emergencies, delicate subjects and leaked secrets before anything else runs.
- [resolution_range.py](examples/resolution_range.py): reports solved questions as a low and a high figure, instead of the most pleasing one.

## Rules we would not bend

1. **Delicate subjects belong to people.** The bot passes them on discreetly and does not name the subject.
2. **Password resets are never its job.** It links to the page that is able to verify the person.
3. **What the asker may not see, the bot does not see.** The workplace login says who is asking.
4. **Each policy topic has one text, one owner and one date for review.**
5. **Anything personal is answered in a direct message.** Channels are for general questions.
6. **No half-empty tickets.** Whoever picks one up can start.
7. **Publish a range.** A person who goes quiet may not have been helped.

## The path of one message

```mermaid
flowchart TD
  M[Someone writes to the bot] --> N{Emergency or delicate subject?}
  N -->|Yes| H[Named person, contacted privately]
  N -->|No| O{About a login or access?}
  O -->|Yes| I[Official reset page or IT, outside the chat]
  O -->|No| K{Covered by an approved policy open to them?}
  K -->|Yes| L[Reply showing source and date]
  K -->|No| Q[Ticket, details already completed]
  L --> R{Solved?}
  R -->|No| Q
  Q --> S[Policy owner hears about the gap]
```

Plain code makes the first decision, before a model receives the text. Cast that net wide. Now and then an innocent question will land with HR, and that is the better kind of mistake.

## What goes wrong, and what to do instead

- **The entire HR drive is fed to the bot.** Staff get told what the 2021 handbook said. Begin with 30 answers that have been approved.
- **The bot has a single account with full HR access.** One bug, and payslips are open to all. Use the asker's own rights for each lookup.
- **It replies in a crowded channel.** A private matter becomes public. Switch to a direct message.
- **Staff are ordered to "ask the bot".** They feel brushed aside. Make sure people remain easy to contact.
- **Managers get a list of who asked what.** The questions dry up. Report on topics and leave names out.

## Learn more

- [A worked estimate of what repeated HR and IT questions cost](https://hexpilotai.com/blog/ai-hr-it-helpdesk-slack-repeat-questions)
- [Keeping answers tied to approved documents](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions)
- [n8n, Make or Zapier?](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste)
- [Where to begin with automation](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit)
- [What the DPDP Act means for businesses in India](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp)
- [RAG, grounding, handoff: a short glossary](https://hexpilotai.com/glossary)
- Security: [password reset advice from OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) and [NIST's text on recovering accounts](https://pages.nist.gov/800-63-4/sp800-63b.html)
- Employers in the UK: [the Acas grievance steps](https://www.acas.org.uk/grievance-procedure-step-by-step)

**Workplaces where many staff have a phone but no desk:** [restaurants](https://hexpilotai.com/industries/restaurants), [schools and coaching centres](https://hexpilotai.com/industries/education-coaching) and [clinics](https://hexpilotai.com/industries/medical-clinics), often spread across several sites.

**Neighbouring services:** [customer support agents that work on tickets](https://hexpilotai.com/solutions/ai-customer-support-agent), [knowledge assistants for customers](https://hexpilotai.com/solutions/business-knowledge-assistant), and [workflows for onboarding and approvals](https://hexpilotai.com/solutions/workflow-automation).

## Contribute

The most useful gift is a better word list for the triage script, above all in a language other than English. Ticket fields for other lines of work are welcome too. Strip out anything that could identify somebody. We last checked the sources in December 2026.

## About us

HexPilot AI is an automation agency in India whose clients can be anywhere in the world. Nothing in this handbook depends on hiring us. To talk it over, [write to a person here](https://hexpilotai.com/contact).

Treat this as general information, not as legal, HR or security advice.

## Licence

MIT for the code, CC BY 4.0 for text and templates. The full wording is in [LICENSE.md](LICENSE.md).
