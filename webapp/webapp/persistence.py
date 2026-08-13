from os import getenv
from sqlalchemy import (
    create_engine,
    Integer,
    String,
    text,
    DECIMAL,
    Text,
)
from sqlalchemy.orm import declarative_base, mapped_column, Session
from pgvector.sqlalchemy import Vector
from sqlalchemy.dialects.postgresql import ARRAY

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


class Persistence:
    """
    A class to handle database persistence in Postgres using SQLAlchemy
    """

    def _generate_db_handle(self) -> Session:
        """
        Generates a database connection to the database
        """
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
        Base.metadata.create_all(engine)
        return Session(engine)

    def find_movie(self, search_term: str) -> list[Movie]:
        print("Searching:" + search_term)
        """
        Given a search term return a list of matching movies
        """
        query = """
        SELECT
          id,
          title,
          average_rating,
          votes,
          year,
          genres,
          embedding <=> embedding(
            model_id => 'text-embedding-004',
            content => '{}'
          )::vector AS distance
        FROM
          movies
        ORDER BY
          distance ASC
        LIMIT 10;
        """.format(
            search_term
        )
        return self.session.execute(text(query)).fetchall()

    def __init__(self) -> None:
        """
        Initializes the database connection
        """
        self.session = self._generate_db_handle()
