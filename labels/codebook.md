# Codebook for hand-labelled reviews (300-review sample)

Each review gets two human labels:
1. `human_sentiment`: the overall tone of the review text as a human reads it — `negative` or `positive`. Base this on the words, not on the star rating. If the stars and the words clearly disagree, record the text-based sentiment and write `stars disagree` in `human_notes`.
2. `human_category`: the main complaint or praise category, using one key below.

The 10 categories below match the NMF k=8 topics plus two positive categories. Examples are illustrative (not copied from the dataset).

| key | one-line definition | illustrative example |
|---|---|---|
| `waste_of_money` | Claims the product is not worth the price / a waste of money. | "Paid full price and it fell apart; total waste." |
| `did_not_work` | Product failed to perform its main function or did not work as advertised. | "Tried it for a week and it did nothing." |
| `poor_quality_returns` | General poor quality, defective item, cheap material, wrong item, return/refund/warranty or seller/shipping problem (catch-all complaint). | "Flimsy plastic, arrived broken, had to return it." |
| `stopped_working_durability` | Worked at first, then stopped working after weeks or months. | "Worked fine for two months then died." |
| `broke_first_use` | Broke immediately, out of the box, or within the first few uses. | "Broke on the very first use." |
| `smell_or_taste` | Smell, scent, flavor or taste is bad, too strong, or wrong (or praised as good). | "Strong chemical smell that never went away." |
| `size_or_fit` | Too small, too large, wrong size, or does not fit as expected. | "Runs much smaller than the size chart." |
| `hair_or_damage` | Hair tool or hair product damages, tangles, burns, or does not work on hair. | "Tangles and pulls my hair out." |
| `works_well` | Positive general performance: works well, easy to use, comfortable, effective. | "Does exactly what it says and is easy to use." |
| `good_value_or_repeat` | Positive price/value, works as well as a brand name, repeat purchase, recommended. | "Half the price of the brand name and works just as well." |
| `other` | None of the above fits, or the text is too vague/short to tell. | "Arrived on time." |

## Labelling rules
- Pick the single main category. If two complaints appear, pick the one the reviewer emphasises most.
- If a 4–5★ review still mentions a problem, label `human_sentiment` by the overall tone of the text (usually positive if praise dominates), and choose the category that matches the main praise.
- If stars and words disagree completely, record the text-based sentiment and add `stars disagree` in `human_notes`.
- Do not copy review text into any file that will be committed to Git.