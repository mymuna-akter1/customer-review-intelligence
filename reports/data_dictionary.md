# Data dictionary — `reviews_clean.parquet`

One row per review. Cleaned sample from Amazon Reviews 2023, category `Health_and_Personal_Care`.

| Column | Type | Description |
|---|---|---|
| `rating` | float | Star rating given by the user, 1.0 to 5.0. |
| `title` | string | Short review headline (empty string if missing). |
| `text` | string | Review body, trimmed. Rows with fewer than 20 characters were dropped. |
| `asin` | string | Product ID of the specific variant. |
| `parent_asin` | string | Parent product ID; variants of the same product share it. Used for the unseen-product split. |
| `timestamp` | int64 | Review time in Unix milliseconds, as provided by the dataset. |
| `helpful_vote` | int64 | Number of helpful votes the review received. |
| `verified_purchase` | bool | Whether the review is marked as a verified purchase. |
| `date` | datetime | `timestamp` converted to a datetime for time-based analysis. |
| `n_words` | int64 | Number of whitespace-separated words in `text`. |
| `review_id` | int64 | Sequential ID assigned after cleaning (0 to 133,679). Stable within this table. |