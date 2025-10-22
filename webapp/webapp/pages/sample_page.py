from __future__ import annotations

from dataclasses import KW_ONLY, field
import typing as t
from os import getenv
from sqlalchemy import (
    create_engine,
    Integer,
    String,
    DECIMAL,
    Text,
)
from sqlalchemy.orm import declarative_base, mapped_column, Session
from pgvector.sqlalchemy import Vector
from sqlalchemy.dialects.postgresql import ARRAY

import rio

from .. import components as comps

Base = declarative_base()


def get_db_engine():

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
    return engine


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


@rio.page(
    name="Sample Page",
    url_segment="",
)
class MovieSearchPage(rio.Component):
    """
    This is our top page
    """

    movies: list[Movie] = []
    session: Session

    def __init__(self) -> None:
        super().__init__()
        session = Session(get_db_engine())
        print(type(session))

    def getdata(self):
        print(self.session)
        data = {"Title": [], "Average Rating": [], "Year": [], "Genre": []}
        return data

    def build(self) -> rio.Component:
        table = rio.Table(self.getdata())
        return rio.Column(
            rio.Text("Movie Search", style="heading2"),
            rio.Text("Search for movies based on the plot"),
            table,
            spacing=2,
            margin=0,
            align_y=0,
        )
