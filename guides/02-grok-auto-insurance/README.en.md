# How to use Grok to ask about US auto insurance quotes

[中文](README.md) · **English** · Kevin Meow’s AI Playbook · Episode 02 · December 21, 2026

Kevin’s renewal costs **$2,800 for six months**. A new quote comes in at **$2,200**. Before you spend the difference on cat food, ask one question. *Is the collision deductible still $500?*

The video and prices are fictional. We checked the offline comparison script with sample data. We haven’t placed an insurance call with Grok or obtained a real quote. Requirements vary by insurer and state.

## Try the $600 example

| Six-month term, same driver and car | Renewal | Quote A | A revised |
|---|---:|---:|---:|
| Total including mandatory fees | $2,800 | $2,200 | $2,480 |
| Collision deductible | $500 | **$1,000** | $500 |
| Comprehensive deductible | $250 | $250 | $250 |

Quote A changes what you pay on a covered collision claim. Ask for a revised quote with the original deductible. Don’t subtract the deductible increase from the premium difference. In this example, once the insurer matches the terms, the revised quote comes in **$320 lower**. See the [NAIC shopping guide](https://content.naic.org/sites/default/files/consumer-auto-shopping-tool.pdf).

## 1. Gather the terms privately

Use your renewal notice and declarations page. Keep the originals on your device. Copy the following into the [blank TSV](quotes.tsv?raw=1) in Excel or Numbers.

- Enter the renewal in the first data row. Match the start date, policy term and payment method. Enter the full dollar total including all mandatory charges. The fees column records charges already included in the total. Use plain numbers without currency signs or separators.
- Match bodily injury and property damage limits as written, both physical damage deductibles, uninsured and underinsured motorist coverage, and applicable MedPay or PIP. Write “None” for confirmed absent coverage. Leave unknown values blank.
- Check rental reimbursement limits, roadside assistance, endorsements, exclusions, and discount requirements. Confirm the same drivers, vehicles, garaging location, use and accurate annual mileage privately. Don’t put names or identifiers in the worksheet.
- Mark Verified as YES only after checking those assumptions and written terms. Use consistent wording. The [California comparison tool](https://interactive.web.insurance.ca.gov/apex/f?p=111:10) illustrates sample profiles. Obtain a quote for your own situation separately.

## 2. Rehearse in chat first

```text
Do not call or submit anything. Role-play an auto insurance agent in [state].
Ask me one question at a time. Use a fictional six-month policy with a $500
collision deductible and a $250 comprehensive deductible. Change one deductible
without announcing it and see if I catch it. End with three follow-up questions.
Do not request identifying information.
```

See the [Grok Bot calling demo at 3:43](https://www.youtube.com/watch?v=V2OVD7K6KBo&t=223s). At review, the [pricing page](https://grok.com/pricing) listed Grok Bot under Premium at $30/month. Check actual calling access, limits, number restrictions and costs in your account. If unavailable, go straight to step 4.

## 3. Optional AI call for general questions

Verify the business line on the insurer’s website. Only proceed if the insurer accepts AI calls and any required prior consent is in place. A public number alone doesn’t establish permission. If uncertain about permission, recording or the type of line, call personally without recording. See the [FCC ruling on artificial voices](https://docs.fcc.gov/public/attachments/FCC-24-17A1_Rcd.pdf).

Paste this into Grok Bot. Review the plan and number before approving the call.

```text
Show me your plan and the verified business number [number] for [insurer] in [state].
Wait for my explicit approval. Make one call only. Identify yourself as an AI
assistant for a consumer and ask if the representative is willing to continue.
If declined, stop. Ask whether they accept new auto customers, how to get a written
like-for-like quote, and how I can submit documents securely myself. Ask about
low-mileage, safe-driver and renters bundle eligibility, monitoring and expiration.
Do not access my accounts or disclose personal data. If verification or consent
is needed, ask how I can take over and end the call. No applications, reports,
purchases, changes, cancellations, callbacks or redials. Separate confirmed facts,
unknowns and next steps. Never invent a quote or treat an estimate as a firm offer.
```

## 4. Request the written quote yourself

Use a verified official channel for personal details. Substitute your actual policy terms in these examples.

> Could you match the coverages, limits and deductibles on my declarations page and send me an itemized written quote? I’m only requesting a quote today.

> What’s the total for six months, including the down payment and all installment fees? Is anything still subject to verification?

> Could you rerun that with a $500 collision deductible and a $250 comprehensive deductible, keeping everything else the same?

Ask what mileage evidence is needed, whether a tracking app is required, whether driving data can raise the price and when each discount expires. Request separate auto-only and bundled prices. Compare combined auto and renters costs over the same period. A quote alone does not establish active coverage.

## 5. Check the figures

Download [sample data](example.tsv?raw=1) and the [Python 3 checker](check_quotes.py?raw=1). Save them alongside your completed quotes.tsv file. The checker runs locally with no dependencies.

```bash
python3 check_quotes.py example.tsv
python3 check_quotes.py quotes.tsv
```

A should flag the collision deductible. A-revised should show $320 lower. If the checker flags a mismatch, ask for clarification before comparing. It only compares the text entered. It cannot detect omitted exclusions, verify eligibility or make coverage decisions. If the phone menu loops, use the insurer’s official quote page. If all you have is a monthly estimate, leave the row unverified.
