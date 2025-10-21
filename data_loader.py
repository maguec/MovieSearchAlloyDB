import json
from os import getenv
from pgvector.sqlalchemy import Vector
from sqlalchemy import (
    create_engine,
    insert,
    select,
    text,
    Integer,
    String,
    DECIMAL,
    Text,
)
from sqlalchemy.orm import declarative_base, mapped_column, Session
from sqlalchemy.dialects.postgresql import ARRAY
from alive_progress import alive_bar

PGUSER = getenv("PGUSER", "postgres")
PGPASSWORD = getenv("PGPASSWORD", "vectorVICTOR")
PGHOST = getenv("PGHOST", "localhost")
PGPORT = getenv("PGPORT", "5432")
PGDB = getenv("PGDB", "movies")

engine = create_engine(
    "postgresql+psycopg://{}:{}@{}:{}/{}".format(
        PGUSER, PGPASSWORD, PGHOST, PGPORT, PGDB
    )
)
with engine.connect() as conn:
    conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    conn.commit()

Base = declarative_base()


class Movie(Base):
    __tablename__ = "movies"
    id = mapped_column(String, primary_key=True)
    title = mapped_column(String)
    genres = mapped_column(ARRAY(String))
    startYear = mapped_column(Integer)
    runtimeMinutes = mapped_column(Integer)
    numVotes = mapped_column(Integer)
    averageRating = mapped_column(DECIMAL(precision=3, scale=2))


Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)
session = Session(engine)

data = []
with open("data/with-embeds.jsonl") as f:
    data = f.readlines()

batch = 0
with alive_bar(len(data)) as bar:
    for row in data:
        r = json.loads(row)
        try:
            y = int(r["instance"]["startYear"])
        except:
            y = 0
        try:
            m = int(r["instance"]["runtimeMinutes"])
        except:
            m = 0
        session.execute(
            insert(Movie),
            dict(
                id=r["instance"]["imdb_id"],
                title=r["instance"]["title"],
                year=y,
                runtimeMinutes=m,
                genres=r["instance"]["genres"],
                numVotes=r["instance"]["numVotes"],
                averageRating=r["instance"]["averageRating"],
            ),
        )
        if batch > 0 and batch % 100 == 0:
            session.commit()
        bar()
        batch += 1
session.commit()
