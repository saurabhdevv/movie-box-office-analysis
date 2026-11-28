# Data-Quality Report

Dataset: TMDB 5000 Movies (`tmdb_5000_movies.csv`), 4,803 rows.

| Check | Rows | Share of data | Handling |
|---|---|---|---|
| Duplicate movie ids | 0 | 0% | None needed |
| Missing release date | 1 | 0.02% | Kept; release year left empty, so the movie is left out of yearly trends |
| Zero or tiny budget (under 1,000) | 1,069 | 22.3% | Set to empty; profit not calculated for these movies |
| Zero or tiny revenue (under 1,000) | 1,449 | 30.2% | Set to empty; excluded from revenue and profit figures |
| Zero vote count | 62 | 1.3% | Rating set to empty so it does not pull averages down |
| No genre listed | 28 | 0.6% | Kept in the movie table; absent from genre results |
| More than one genre | 3,875 | 80.7% | Split into a bridge table; each movie counts fully in every genre it has |

## Result
- Rows before cleaning: 4,803
- Rows after cleaning: 4,803 (no rows removed, only invalid values set to empty)

## Notes
- Profit = revenue - budget, calculated only when both values are valid.
- Because 80.7% of movies have several genres, genre totals overlap and do not add up to the overall total.
- Ratings based on very few votes can be unreliable, so small genres may rank unusually high or low.

## Verification
Average rating and average revenue for Action, Comedy and Drama were checked three ways and matched: manually in Excel on the raw file, with an Oracle SQL query, and in the Power BI dashboard.

| Genre | Movies | Avg rating | Avg revenue |
|---|---|---|---|
| Action | 1,154 | 6.02 | about 174.3M |
| Comedy | 1,722 | 5.99 | about 105.5M |
| Drama | 2,297 | 6.45 | about 79.0M |
