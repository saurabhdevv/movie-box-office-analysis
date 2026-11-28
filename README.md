# Movie Ratings and Box-Office Analysis

## Problem Statement
Which genres earn the most and are rated the highest, how have ratings and revenue changed over the years, and which movies were the most profitable?

## KPI Definitions
| KPI | Definition |
|---|---|
| Total Movies | Count of movies |
| Avg Rating | Average of vote_average (movies with vote_count > 0) |
| Total Revenue | Sum of revenue (revenue >= 1000) |
| Avg Revenue | Average of revenue per movie |
| Profit | revenue - budget (only when both are valid) |
| Avg Profit | Average of profit |

## Data Source
TMDB 5000 Movie Dataset (Kaggle): `tmdb_5000_movies.csv`. Place it in this folder.

## Schema
```mermaid
erDiagram
    FACT_MOVIE ||--o{ BRIDGE_MOVIE_GENRE : has
    DIM_GENRE ||--o{ BRIDGE_MOVIE_GENRE : tags
    FACT_MOVIE {
        number movie_id PK
        varchar title
        date release_date
        number release_year
        number budget
        number revenue
        number profit
        number vote_average
        number vote_count
    }
    DIM_GENRE {
        number genre_id PK
        varchar genre_name
    }
    BRIDGE_MOVIE_GENRE {
        number movie_id FK
        number genre_id FK
    }
```

## Steps
1. `pip install pandas numpy oracledb`
2. `python clean.py` creates `movies_clean.csv`, `genres_clean.csv`, `genre_check.csv`, `dq_report.txt`, `insights.txt`
3. In Oracle, run the CREATE TABLE statements for `stg_movies` and `stg_genres` from `movies.sql`
4. Edit the login in `load.py`, then `python load.py`
5. Run the rest of `movies.sql` (dimension, fact, bridge, views, queries)
6. Build the dashboard in Power BI (below)

## Test Cases and Handling
| Case | Handling |
|---|---|
| Missing budget | Budget under 1000 set to null; profit left null |
| Zero revenue | Revenue under 1000 set to null; excluded from revenue and profit |
| Multiple genres per movie | Each movie counts fully in every genre it has (bridge table); genre totals overlap and do not add up to the overall total |
| No genre | Kept in movies, absent from genre results |
| Duplicate ids | First row kept |
| No votes | Rating set to null |

## Verification
Open `tmdb_5000_movies.csv` in Excel and compute average vote_average and average revenue (ignoring revenue under 1000) for movies containing Action, Comedy and Drama. Compare with `genre_check.csv`, the last query in `movies.sql`, and the Power BI table. All three must match.

## Power BI
1. Get Data > Oracle Database. Load `fact_movie`, `dim_genre`, `bridge_movie_genre` (or the views)
2. Relationships: `fact_movie[movie_id]` to `bridge_movie_genre[movie_id]` (one to many), `dim_genre[genre_id]` to `bridge_movie_genre[genre_id]` (one to many). Set the dim_genre filter direction to Both
3. Measures:
```
Total Movies = COUNTROWS(fact_movie)
Avg Rating = AVERAGE(fact_movie[VOTE_AVERAGE])
Total Revenue = SUM(fact_movie[REVENUE])
Avg Profit = AVERAGE(fact_movie[PROFIT])
```
4. Visuals: KPI cards for the four measures, bar chart of avg rating by genre, bar chart of total revenue by genre, line chart of total revenue and avg rating by release_year, table of top 10 movies by profit (Top N filter on PROFIT)
5. Slicers: genre, release_year
6. Drill-down: add release_year to the line chart axis and enable drill
7. Save as `movies.pbix`

## Acceptance Check
- Genre rating and revenue match manual check for 3 genres
- Multi-genre handling documented above
- Top 10 movies by profit shown

## Deliverables Checklist
- Problem statement and KPIs: this file
- Schema diagram: this file
- Python script: `clean.py`, `load.py`
- Oracle SQL: `movies.sql`
- Dashboard: `movies.pbix`
- Data-quality report: `dq_report.txt`
- Insights summary: `insights.txt`
- GitHub repository: push this folder (`git init`, `git add .`, `git commit`, `git push`)
- Demo video: screen-record the dashboard for 2 to 3 minutes
