#!/usr/bin/env python

import csv
import json

movies = []
summaries = []

with open("data/movies.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        for paragraph in row["plot_synopsis"].split("\n"):
            summaries.append({"imdb_id": row["imdb_id"], "summary": paragraph})
        del row["plot_synopsis"]
        movies.append(row)

with open("data/main_table.json", "w") as f:
    json.dump(movies, f)

with open("data/summaries.json", "w") as f:
    json.dump(summaries, f)
