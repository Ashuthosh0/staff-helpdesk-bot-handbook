# 2. Policies and the people who own them

A bot cannot be clearer than the text it reads. Much policy text was drafted with a future dispute in mind, and is little use to someone with a quick question on a Tuesday. Both kinds of writing have a place, and one page can hold them.

## Round up the copies

For each of your 20 commonest topics, look through the onboarding pack, the intranet, the drive and old email. The leave policy alone will probably turn up in several versions. Then:

1. Find out from HR, or from the person who signed it, which version applies.
2. Label it with a date and a version number.
3. Put the rest in an archive outside the bot's reach.
4. Record whose decision it was.

You may also discover rules that managers made up as they went along. The bot must not be the one to publish those. Take them to HR and get a decision.

## Answer first, rule second

Our [policy page layout](../templates/policy-page-layout.md) opens with a plain reply and keeps the formal wording below it. Compare these two.

**As written by lawyers**

> 4.3 Annual leave which has accrued but has not been taken may be carried over to the following leave year up to a limit of five (5) days, where operational requirements allow and the line manager so decides.

**As a page staff can use**

> **Can I carry leave into next year?**
> You can, for as many as 5 days, once your manager has said yes. Request it before 30 November, and take those days by 31 March.
> *Covers:* permanent employees in the UK and India. *Does not cover:* contractors.
> *Formal text:* section 4.3 of Leave policy v6.

The rewrite also deals with the follow-ups: "What's the deadline?" and "Am I covered?"

That second one, **who the rule covers**, is the detail most pages forget. Expenses, holidays, notice and leave vary with grade, contract and country. Give a colleague in Pune the UK rule and it is a wrong answer, beautifully phrased or not. Tag every section with its country and contract type, and have the bot ask whenever it is unsure which one fits.

## Put a name on every page

- **Policy owner:** makes sure the text is right and approves every edit.
- **Agent owner:** runs the tests and sorts out the gaps.
- **HR lead:** looks after tone and the list of delicate topics.
- **IT lead:** looks after logs, access rules and IT guides.
- **Legal or adviser:** checks whatever has a legal effect.

Write a person's name here, not "HR". Add their pages to the checklist for when they leave, next to the laptop.

How often to review depends on the risk. Rates and payroll dates need it every year, ahead of the new year. IT guides need it whenever important software changes. For the rest, yearly is enough. When a review is overdue, the bot should mention the date and point to the owner.

## IT guides look different

Keep the steps short, and let people see whether each one worked. Take a VPN problem:

1. **See if other websites open.** You should get a page. If you do not, the internet connection is at fault: use guide 4.
2. **Close the VPN app completely, then start it.** You should get a sign-in window. If you do not, carry on to step 3.
3. **Restart the laptop.** The VPN should connect. If it does not, raise a ticket.

Stop at three. Beyond that, people start to feel stuck. Keep out anything that requires administrator rights or alters a security setting, because IT has to do that.

Let the bot give a single step, then wait for the reply. Nobody reads nine at once.

## Thirty answers, written by people

Write out ideal replies to the 30 most frequent questions, and have HR and IT approve every one. You gain three things: text the bot can use as it stands, a model for its tone, and a test set for which you know the right answers.

Plan on roughly two days. A company that cannot find two days for this will not get a working bot.

## What a good reply looks like

| Situation | Say | Do not say |
|---|---|---|
| The policy covers it | "Yes. With your manager's agreement by 30 November, you can carry up to 5 days. (Leave policy v6, July 2026)" | "Leave carry-over is subject to policy." |
| Nothing is written | "Our policies don't cover this. Anil in HR has your question and will answer by noon tomorrow." | "Most companies usually allow..." |
| It depends on the person | "Contractors have a different rule. Which are you, contract or permanent?" | Whatever seems likely |

Pay most attention to the second line. Language models have absorbed plenty about leave at other companies, and not one word of it is your policy. Holding the bot to approved text is known as grounding. Our article on [knowledge assistants](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions) explains how, and the [glossary](https://hexpilotai.com/glossary) has a short definition.

## Could an answer be held against you?

Staff may one day quote what the bot told them. To lower that risk:

- Name the policy and version in every reply.
- Make the policy page the authority. Where it matters, the bot should say so.
- Leave interpretation to HR, for example "Would this count as misconduct?"
- Store old versions, so you can show which was in force on any date.

Treat this as general information. An employment lawyer can tell you what applies in your country.

## More than one language

Pick one master version. Each translation should state which version it was made from, and a person should check it. In chat, people should be free to write in their own way, mixing Hindi and English if they like. Try that out with actual colleagues, just as you would when [testing a Hinglish phone line](https://hexpilotai.com/blog/hindi-hinglish-ai-voice-agent-testing).

Next: [privacy and delicate topics](03-privacy-and-delicate-topics.md).
