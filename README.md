# Contact options on 2,000 roofing homepages

**How often did a roofing homepage with a tap-to-call link also have a form with phone and email fields?** In this sample, 769 of 1,689 pages with a call link had such a form in the initial HTML (45.5%). The other 920 lacked a detectable match (54.5% of pages with a call link, or 46.0% of the full sample).

[Read the study and methodology at Zafent Research](https://zafent.com/research/roofing-websites-by-country/) · [Explore the anonymized rows](observations.csv) · [Verify the figures](verify.py)

![A comparison of call links and contact forms in four 500-page samples. Exact values follow in the table.](contact-options.svg)

## What the counts mean

Each row in the CSV represents one sampled homepage on 28 December 2026. A call link is a detected `tel:` link. A matching form is one HTML form with signals for both phone and email inputs. These are the only two features used to assign the four columns below.

| Sample | Both | Call link without matching form | Matching form without call link | Neither detected | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| United States | 212 | 242 | 13 | 33 | 500 |
| United Kingdom | 166 | 244 | 27 | 63 | 500 |
| Canada | 166 | 235 | 27 | 72 | 500 |
| Australia | 225 | 199 | 23 | 53 | 500 |
| **All sampled pages** | **769** | **920** | **90** | **221** | **2,000** |

A page in the second column of counts could still offer a contact page, a booking widget, email, text or a shorter form. The test could miss elements added later by JavaScript and could count a form intended for another purpose. No calls or enquiries were placed. The results cannot establish missed leads, conversion rates, response times or revenue.

## Could a homeowner start a written enquiry?

Picture a homeowner who spots a leak after the office closes. A call button is easy to find, but can they start a written enquiry from the same page?

Of the 920 homepages with a call link and no matching form, **523 had an email or SMS link**. The other **397 had neither link**. Those 397 represent **23.5% of the 1,689 homepages with a call link**. The distinction matters when estimating how many pages offer another way to get in touch.

| Country report and sample method | Call link, no matching form | Email or SMS link present | Neither link detected | Neither as % of the first count |
| --- | ---: | ---: | ---: | ---: |
| [United States](https://zafent.com/research/us-roofing-website-study/) | 242 | 105 | 137 | 56.6% |
| [United Kingdom](https://zafent.com/research/uk-roofing-website-study/) | 244 | 166 | 78 | 32.0% |
| [Canada](https://zafent.com/research/ca-roofing-website-study/) | 235 | 138 | 97 | 41.3% |
| [Australia](https://zafent.com/research/au-roofing-website-study/) | 199 | 114 | 85 | 42.7% |
| **All four samples** | **920** | **523** | **397** | **43.2%** |

This analysis uses the same four fields across all samples. We counted each page once, even if it offered both email and SMS. A printed address, WhatsApp, a shorter form, live chat or a contact page could still give the homeowner a way to write. The figures describe the initial HTML only. The samples were selected differently, so country percentages should not be treated as national rankings.

**For roofing teams.** Open your homepage on a phone after closing time. Without dialing, try to describe a leak, add a photo and find out when to expect a reply. Record which step first requires a call. This practical test goes beyond what a scan of HTML can measure.

## Reproduce the tables and chart

Run `python3 verify.py` with Python 3.9 or newer from this directory. The script checks the published CSV fingerprint, column names, row IDs, binary values and market sizes. It recomputes both tables from the rows and compares the re-created SVG with the committed chart. It uses only the standard library and makes no network requests.

Run `python3 verify.py --write` to regenerate the chart. This reproduces the analysis of the released observations. It does not re-crawl the original sites.

## Data and sampling

- `row_id` is an anonymous identifier. `market` identifies the sample. In each remaining column, 1 means the feature was detected and 0 means the check did not detect it.
- `call_link`, `sms_link` and `email_link` indicate direct telephone, SMS and email links. `dual_form` indicates a matching form.
- `free_offer`, `emergency` and `round_clock` flag selected English phrases about free quotes, estimates or inspections, emergencies and round-the-clock service. Country reports may also show local wording checks that are absent from this combined dataset.
- The US sample came from a manufacturer directory with 125 sites per US Census region. The other samples used local domains discovered through the Common Crawl host graph and filtered for relevance. We examined the initial HTML of reachable sites.
- Each sample contains 500 sites. The selection methods and coverage differ. These descriptive figures cannot be used to rank national markets or estimate population rates.

See the [field definitions and selection rules](https://zafent.com/research/roofing-websites-by-country/field-guide.txt). The CSV here is a copy of the [published anonymized dataset](https://zafent.com/research/roofing-websites-by-country/observations.csv). It contains no business names, contact details, domain names or personal data.

## Citation

Huzaifa, Muhammad. *2,000 Roofing Websites Studied | Call, Form & SMS Data.* Zafent Research, 28 December 2026. [Study and source data](https://zafent.com/research/roofing-websites-by-country/).

When quoting a percentage, include its denominator, sample, date and initial HTML limitation.
