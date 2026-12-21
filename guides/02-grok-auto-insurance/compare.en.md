# Comparing US auto quotes

[← Grok Bot calling guide](README.en.md) · [中文](compare.md)

Fictional example. The offline checker was tested with sample data.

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

## 2. Check the figures

Download [sample data](example.tsv?raw=1) and the [Python 3 checker](check_quotes.py?raw=1). Save them alongside your completed quotes.tsv file. The checker runs locally with no dependencies.

```bash
python3 check_quotes.py example.tsv
python3 check_quotes.py quotes.tsv
```

A should flag the collision deductible. A-revised should show $320 lower. If the checker flags a mismatch, ask for clarification before comparing. It only compares the text entered. It cannot detect omitted exclusions, verify eligibility or make coverage decisions. If the phone menu loops, use the insurer’s official quote page. If all you have is a monthly estimate, leave the row unverified.
