# Movie Ratings and Box-Office Analysis

## Problem Statement
Which movie genres earn the most and are rated the highest, how have ratings and revenue changed over the years, and which movies were the most profitable?

## KPI Definitions
| KPI | Definition |
|---|---|
| Total Movies | Count of movies |
| Avg Rating | Average of vote_average (movies with at least one vote) |
| Total Revenue | Sum of revenue (valid revenue only) |
| Avg Revenue | Average revenue per movie |
| Profit | revenue - budget (only when both are valid) |
| Avg Profit | Average of profit |

## Tools
Python (pandas, numpy, oracledb), Oracle Database XE 21c, SQL Developer, Power BI Desktop, GitHub

## Data Source
TMDB 5000 Movie Dataset (Kaggle), file `tmdb_5000_movies.csv`. It is not included in this repository, so download it from Kaggle and place it in the project folder.

## Project Files
| File | Purpose |
|---|---|
| `clean.py` | Cleans the data, splits genres, creates the cleaned CSVs, data-quality counts and genre check |
| `load.py` | Loads the cleaned CSVs into Oracle staging tables |
| `movies.sql` | Creates the Oracle tables, views and queries |
| `Movies.pbix` | Power BI dashboard connected to Oracle |
| `dq_report.md` | Data-quality report |
| `insights.md` | Insights summary |
| `screenshots/` | Verification proof images |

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
A movie can have several genres, so a bridge table links movies to genres. Each movie counts fully in every genre it has, which means genre totals overlap and do not add up to the overall total.

## How to Run
1. Install the libraries: `pip install pandas numpy oracledb`
2. Download `tmdb_5000_movies.csv` and place it in the project folder
3. Run `python clean.py`
4. In Oracle, run the first two CREATE TABLE statements in `movies.sql` (`stg_movies` and `stg_genres`)
5. Set the database password for the session in PowerShell: `$env:ORA_PWD="your password"`
6. Edit the host in `load.py` (the `dsn` value) to match your Oracle server, then run `python load.py`
7. Run the rest of `movies.sql` to create the dimension, fact and bridge tables and the views
8. Open `movies.pbix`. To rebuild it, use Get data > Oracle database with the server `host/XEPDB1`, and load each table with a SQL statement such as `SELECT * FROM system.fact_movie`

## Data Cleaning Summary
- Budget or revenue under 1,000 is treated as missing
- Ratings with zero votes are treated as missing
- Profit is calculated only when both budget and revenue are valid
- Genres are split into a separate table, one row per movie and genre

Full counts and handling are in [dq_report.md](dq_report.md).

## Verification
Average rating and average revenue for Action, Comedy and Drama were checked in three places and matched:
1. Manually in Excel on the raw file
2. With an Oracle SQL query
3. In the Power BI dashboard

| Genre | Movies | Avg rating | Avg revenue |
|---|---|---|---|
| Action | 1,154 | 6.02 | about 174.3M |
| Comedy | 1,722 | 5.99 | about 105.5M |
| Drama | 2,297 | 6.45 | about 79.0M |

## Dashboard
The dashboard has KPI cards, average rating and total revenue by genre, a yearly revenue line chart with year-to-month drill-down, a top 10 movies by profit table, and slicers for genre and release year.

## Key Insights
- Adventure has the highest total revenue, with Action close behind
- Drama is rated highest among the three large genres, while Action earns far more per movie
- A few blockbusters, led by Avatar, account for the most profit
- Revenue has grown sharply since the 1980s

Full summary in [insights.md](insights.md).

## Screenshots

### Excel check
![Excel Action rating](Screenshots/Excel_Action_Rating.png)
![Excel Action revenue](Screenshots/Excel_Action_Revenue.png)
![Excel Comedy rating](Screenshots/Excel_Comedy_Rating.png)
![Excel Comedy revenue](Screenshots/Excel_Comedy_Revenue.png)
![Excel Drama rating](Screenshots/Excel_Drama_Rating.png)
![Excel Drama revenue](Screenshots/Excel_Drama_revenue.png)

### Python check
![Genre check](Screenshots/Genre_Rating_Revenue.png)

### SQL check
![SQL verification](Screenshots/SQL_verification_Proof.png)

### Power BI dashboard (Oracle)
![Dashboard](Screenshots/dashboard_full.png)
![Action](Screenshots/powerbi_oracle_action.png)
![Comedy](Screenshots/powerbi_oracle_comedy.png)
![Drama](Screenshots/powerbi_oracle_drama.png)

### Power BI dashboard (CSV version)
![Action CSV](Screenshots/Action.png)
![Comedy CSV](Screenshots/Comedy.png)
![Drama CSV](Screenshots/Drama.png)

## Notes
- A demo video is not included.
- The database password is read from the `ORA_PWD` environment variable and is not stored in the code.
