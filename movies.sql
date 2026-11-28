CREATE TABLE stg_movies (
    movie_id      NUMBER,
    title         VARCHAR2(300),
    release_date  DATE,
    release_year  NUMBER(4),
    budget        NUMBER,
    revenue       NUMBER,
    profit        NUMBER,
    runtime       NUMBER,
    vote_average  NUMBER(4,2),
    vote_count    NUMBER,
    popularity    NUMBER
);

CREATE TABLE stg_genres (
    movie_id    NUMBER,
    genre_name  VARCHAR2(50)
);

CREATE TABLE dim_genre (
    genre_id    NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    genre_name  VARCHAR2(50) UNIQUE NOT NULL
);

CREATE TABLE fact_movie AS SELECT * FROM stg_movies;
ALTER TABLE fact_movie ADD PRIMARY KEY (movie_id);

INSERT INTO dim_genre (genre_name)
SELECT DISTINCT genre_name FROM stg_genres;

CREATE TABLE bridge_movie_genre AS
SELECT g.movie_id, d.genre_id
FROM stg_genres g
JOIN dim_genre d ON d.genre_name = g.genre_name;

ALTER TABLE bridge_movie_genre ADD PRIMARY KEY (movie_id, genre_id);
ALTER TABLE bridge_movie_genre ADD FOREIGN KEY (movie_id) REFERENCES fact_movie (movie_id);
ALTER TABLE bridge_movie_genre ADD FOREIGN KEY (genre_id) REFERENCES dim_genre (genre_id);

CREATE VIEW vw_genre_summary AS
SELECT d.genre_name,
       COUNT(*)                     AS movies,
       ROUND(AVG(m.vote_average),2) AS avg_rating,
       SUM(m.revenue)               AS total_revenue,
       ROUND(AVG(m.revenue))        AS avg_revenue
FROM fact_movie m
JOIN bridge_movie_genre b ON b.movie_id = m.movie_id
JOIN dim_genre d ON d.genre_id = b.genre_id
GROUP BY d.genre_name;

CREATE VIEW vw_top10_profit AS
SELECT title, release_year, budget, revenue, profit
FROM fact_movie
WHERE profit IS NOT NULL
ORDER BY profit DESC
FETCH FIRST 10 ROWS ONLY;

CREATE VIEW vw_yearly_trend AS
SELECT release_year,
       COUNT(*)                     AS movies,
       ROUND(AVG(vote_average),2)   AS avg_rating,
       SUM(revenue)                 AS total_revenue
FROM fact_movie
WHERE release_year IS NOT NULL
GROUP BY release_year;

SELECT * FROM vw_genre_summary ORDER BY total_revenue DESC;

SELECT * FROM vw_top10_profit;

SELECT * FROM vw_yearly_trend ORDER BY release_year;

SELECT d.genre_name, COUNT(*) AS movies, ROUND(AVG(m.vote_average),2) AS avg_rating, ROUND(AVG(m.revenue),2) AS avg_revenue
FROM fact_movie m
JOIN bridge_movie_genre b ON b.movie_id = m.movie_id
JOIN dim_genre d ON d.genre_id = b.genre_id
WHERE d.genre_name IN ('Action','Comedy','Drama')
GROUP BY d.genre_name;
SELECT COUNT(*) FROM stg_movies;
SELECT COUNT(*) FROM stg_genres;
SELECT * FROM vw_genre_summary ORDER BY total_revenue DESC;
SELECT * FROM vw_top10_profit;
SELECT * FROM vw_yearly_trend ORDER BY release_year;