import json
import numpy as np
import pandas as pd

raw = pd.read_csv("tmdb_5000_movies.csv")

dq = {
    "raw_rows": len(raw),
    "duplicate_ids": int(raw.duplicated("id").sum()),
    "missing_release_date": int(raw.release_date.isna().sum()),
    "zero_or_tiny_budget": int((raw.budget < 1000).sum()),
    "zero_or_tiny_revenue": int((raw.revenue < 1000).sum()),
    "zero_vote_count": int((raw.vote_count == 0).sum()),
    "no_genre": int((raw.genres == "[]").sum()),
    "multi_genre": int((raw.genres.apply(lambda s: len(json.loads(s))) > 1).sum()),
}

movies = raw.drop_duplicates("id").copy()
movies["release_date"] = pd.to_datetime(movies.release_date, errors="coerce")
movies["release_year"] = movies.release_date.dt.year
movies.loc[movies.budget < 1000, "budget"] = np.nan
movies.loc[movies.revenue < 1000, "revenue"] = np.nan
movies.loc[movies.vote_count == 0, "vote_average"] = np.nan
movies["profit"] = movies.revenue - movies.budget

genres = movies[["id", "genres"]].copy()
genres["genre_name"] = genres.genres.apply(lambda s: [g["name"] for g in json.loads(s)])
genres = genres.explode("genre_name").dropna(subset=["genre_name"])
genres = genres.rename(columns={"id": "movie_id"})[["movie_id", "genre_name"]]

movies = movies.rename(columns={"id": "movie_id"})[
    ["movie_id", "title", "release_date", "release_year", "budget", "revenue",
     "profit", "runtime", "vote_average", "vote_count", "popularity"]
]

merged = movies.merge(genres, on="movie_id")
check = (
    merged[merged.genre_name.isin(["Action", "Comedy", "Drama"])]
    .groupby("genre_name")
    .agg(movies=("movie_id", "count"),
         avg_rating=("vote_average", "mean"),
         avg_revenue=("revenue", "mean"))
    .round(2)
)

top_profit = movies.dropna(subset=["profit"]).nlargest(10, "profit")[["title", "profit"]]
by_genre = merged.groupby("genre_name").agg(
    avg_rating=("vote_average", "mean"), total_revenue=("revenue", "sum")
)

movies.to_csv("movies_clean.csv", index=False)
genres.to_csv("genres_clean.csv", index=False)
check.to_csv("genre_check.csv")

with open("dq_report.txt", "w") as f:
    for k, v in dq.items():
        f.write(f"{k}: {v}\n")
    f.write(f"clean_rows: {len(movies)}\n")

with open("insights.txt", "w") as f:
    f.write(f"Highest rated genre: {by_genre.avg_rating.idxmax()}\n")
    f.write(f"Highest revenue genre: {by_genre.total_revenue.idxmax()}\n")
    f.write("Top 10 movies by profit:\n")
    f.write(top_profit.to_string(index=False))

print(check)
print(top_profit)
