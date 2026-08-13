import json
from os import getenv
from pgvector.sqlalchemy import Vector
from sqlalchemy import (
    create_engine,
    insert,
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
BATCH_SIZE = 500

engine = create_engine(
    "postgresql+psycopg://{}:{}@{}:{}/{}".format(
        PGUSER, PGPASSWORD, PGHOST, PGPORT, PGDB
    )
)
with engine.connect() as conn:
    conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    conn.execute(text("CREATE EXTENSION IF NOT EXISTS google_ml_integration"))
    conn.execute(text("GRANT EXECUTE ON FUNCTION google_ml.embedding TO postgres"))
    conn.commit()

Base = declarative_base()


class Movie(Base):
    __tablename__ = "movies"
    id = mapped_column(String, primary_key=True)
    title = mapped_column(String)
    genres = mapped_column(ARRAY(String))
    year = mapped_column(Integer)
    runtime = mapped_column(Integer)
    votes = mapped_column(Integer)
    average_rating = mapped_column(DECIMAL(precision=3, scale=2))
    embedding = mapped_column(Vector(768))
    synopsis = mapped_column(Text)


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
                runtime=m,
                genres=r["instance"]["genres"],
                votes=r["instance"]["numVotes"],
                average_rating=r["instance"]["averageRating"],
                embedding=r["predictions"][0]["embeddings"]["values"],
                synopsis=r["instance"]["content"],
            ),
        )
        if batch > 0 and batch % BATCH_SIZE == 0:
            session.commit()
        bar()
        batch += 1
session.commit()
