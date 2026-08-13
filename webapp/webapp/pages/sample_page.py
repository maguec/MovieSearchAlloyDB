from __future__ import annotations

from dataclasses import KW_ONLY, field
from re import search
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
from .. import persistence


@rio.page(
    name="Sample Page",
    url_segment="",
)
class MovieSearchPage(rio.Component):
    """
    This is our top page
    """

    movies: list[persistence.Movie] = []
    search_term: str = ""

    def getdata(self, search_term):
        pers = persistence.Persistence()
        data = {"Title": [], "Year": [], "Average Rating": [], "Votes": [], "Genre": []}
        if search_term == "":
            return data
        else:
            movies = pers.find_movie(search_term)
            for movie in movies:
                data["Title"].append(movie[1]),
                data["Average Rating"].append(movie[2])
                data["Year"].append(movie[4])
                data["Votes"].append(movie[3])
                data["Genre"].append(",".join(movie[5]))
            return data

    def build(self) -> rio.Component:
        table = rio.Table(
            self.getdata(self.search_term),
        )
        return rio.Column(
            rio.Text("Movie Search", style="heading2"),
            rio.Text("Search for movies based on the plot"),
            rio.TextInput(
                label="Search Term",
                text=self.search_term,
                on_confirm=lambda event: setattr(self, "search_term", event.text),
            ),
            table,
            spacing=2,
            margin=0,
            align_y=0,
        )
