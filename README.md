# Customer review intelligence — Health & Personal Care

**One-line result:** On 133,680 Amazon reviews from Health & Personal Care, "waste of money" is the complaint most strongly tied to low ratings (−0.205 stars vs the average negative review), while "bad smell/taste" and "did not work" are the fastest-growing complaints over the last decade.

## Question

In one product category, what do customers praise and complain about, which complaints pull ratings down the most, and how do complaints change over time?

## Data

Amazon Reviews 2023, category `Health_and_Personal_Care`, from the McAuley Lab (UC San Diego) official dataset page: `https://amazon-reviews-2023.github.io/`.

**License / terms:** the dataset has no explicit open-source license. The authors state it is released primarily for research purposes and that they cannot dictate terms of use. Raw reviews and user IDs are therefore kept out of GitHub; only aggregate results, review IDs and derived labels are committed.

**Raw file:** `data/raw/Health_and_Personal_Care.jsonl.gz` (494,121 reviews, 69.5 MB). A fixed-seed random sample of 150,000 reviews was taken; after cleaning, 133,680 reviews remain (date range 2001-09-05 to 2023-09-11).

## Approach

- **Cleaning:** dropped `images` and `user_id`, trimmed text, removed reviews shorter than 20 characters, removed duplicate `(parent_asin, text)` pairs. Language check on 5,000 reviews: 97.64% English (all reviews kept, noted as a limitation).
- **Sentiment:** TF-IDF (1–2 gram) + Logistic Regression, compared against a majority-class baseline and a VADER lexicon baseline. Split by time (first 70% train, next 15% validation, last 15% test), plus a second split by product (`parent_asin`) to test unseen products. Three-star reviews were left out of the sentiment model.
- **Topics:** NMF on TF-IDF (k=8, stable across 3 seeds) and BERTopic on a 20,000-review sample for comparison. NMF was chosen for the rest of the work and the app.
- **Human check:** codebook with 11 categories, 300 reviews hand-labelled (200 negative, 100 positive), a 50-review re-label for Cohen's kappa, and a comparison between NMF topics and human categories.
- **Insights:** topic shares, monthly trends with 3-month rolling averages, and an OLS regression of rating on topic indicators + verified purchase + log review length (HC3 robust standard errors).

## Key results

- **Rating shape:** J-shaped. 5★ 79,418 | 4★ 15,641 | 3★ 10,543 | 2★ 8,376 | 1★ 19,702.
- **VADER baseline (20,000 sample):** Spearman rho = 0.480; about 30% of 1★ reviews were labelled positive by VADER, so a trained model was needed.
- **Sentiment model (validation):** macro-F1 **0.895**, PR-AUC (negative) **0.927** — vs majority-class macro-F1 0.426 and VADER 0.731 / PR-AUC 0.642.
- **Unseen products:** macro-F1 **0.901**, PR-AUC **0.929** (no product overlap between train and test).
- **Final time-split test (touched once):** macro-F1 **0.887**, PR-AUC **0.919**, accuracy 0.904; negative recall 0.906, precision 0.787.
- **Error analysis (50 validation mistakes by hand):** mixed_review 25, product_specific 13, other 6, stars_disagree 5, sarcasm 0.
- **Topics (NMF k=8):** poor quality/returns (catch-all) 56.3%, bad smell/taste 11.6%, did not work 8.8%, too small/doesn't fit 6.8%, waste of money 6.5%, hair damage 3.6%, broke on first use 3.3%, stopped working 3.2%.
- **Rating regression:** waste of money −0.205 stars (95% CI −0.221 to −0.190, p < 0.001); broke on first use −0.062; stopped working −0.049; did not work −0.041; too small +0.055; bad smell/taste +0.024. R² = 0.021.
- **Monthly trend (first 12 vs last 12 plotted months):** growing — bad smell/taste +2.8 pp, did not work +2.4 pp, stopped working +1.7 pp, waste of money +1.7 pp; shrinking — catch-all poor quality/returns −6.2 pp.

### Charts

![Rating distribution](reports/01_rating_distribution.png)
![Review length by rating](reports/02_review_length_by_rating.png)
![Reviews per month](reports/03_reviews_per_month.png)
![Verified share by rating](reports/04_verified_share_by_rating.png)
![Helpful votes by rating](reports/05_helpful_votes_by_rating.png)
![Test confusion matrix](reports/06_test_confusion_matrix.png)
![Topic share and mean rating](reports/07_topic_share_and_rating.png)
![Topic monthly trends](reports/08_topic_monthly_trends.png)
![Rating regression coefficients](reports/09_rating_regression_coefficients.png)

## Human check

- 300 reviews hand-labelled with a codebook (`labels/codebook.md`); text-based sentiment agreed with the star-based sentiment on **99.3%** of reviews (2 disagreements: sample 43 and sample 230).
- NMF topic vs human category overall agreement: **45.0%** (best: did_not_work 0.696; weakest: waste_of_money 0.200 — mostly because the catch-all topic is very broad).
- 50 reviews re-labelled: Cohen's kappa **1.000** for sentiment, **0.95** for category (raw agreement 96%, 48/50).
- Only IDs and labels are in `labels/human_labels_300.csv` — no review text.

## App

Small Streamlit app in `app/app.py`: paste a review to get the probability that it is negative and its strongest complaint topic, plus a topic explorer showing the monthly share chart from `reports/topic_monthly_share.csv`.

Run locally from the repo root:
