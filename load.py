import oracledb
import pandas as pd
import os

movies = pd.read_csv("movies_clean.csv")
genres = pd.read_csv("genres_clean.csv")

def rows(df):
    return df.astype(object).where(df.notna(), None).values.tolist()

conn = oracledb.connect(user="system", password=os.environ["ORA_PWD"], dsn="192.168.1.80/XEPDB1")
cur = conn.cursor()

cur.executemany(
    """INSERT INTO stg_movies VALUES
       (:1, :2, TO_DATE(:3,'YYYY-MM-DD'), :4, :5, :6, :7, :8, :9, :10, :11)""",
    rows(movies),
)
cur.executemany("INSERT INTO stg_genres VALUES (:1, :2)", rows(genres))
conn.commit()
conn.close()
