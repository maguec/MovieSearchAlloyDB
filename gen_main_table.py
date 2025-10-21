#!/usr/bin/env python

import csv
import json

movies = []
summaries = []
basics = {}
ratings = {}

with open("data/title.basics.tsv") as b:
    tsv_reader = csv.DictReader(b, delimiter="\t")
    for row in tsv_reader:
        try:
            g = row["genres"].split(",")
        except:
            g = []
        basics[row["tconst"]] = {
            "startYear": row["startYear"],
            "runtimeMinutes": row["runtimeMinutes"],
            "genres": g,
        }


with open("data/title.ratings.tsv") as b:
    tsv_reader = csv.DictReader(b, delimiter="\t")
    for row in tsv_reader:
        ratings[row["tconst"]] = {
            "averageRating": row["averageRating"],
            "numVotes": row["numVotes"],
        }


with open("data/summaries.jsonl", "w") as outfile:
    with open("data/movies.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["content"] = row["plot_synopsis"].replace("\n", " ").replace("\r", "")
            try:
                row["startYear"] = basics[row["imdb_id"]]["startYear"]
                row["runtimeMinutes"] = basics[row["imdb_id"]]["runtimeMinutes"]
                row["genres"] = basics[row["imdb_id"]]["genres"]
            except:
                row["startYear"] = 1500
                row["runtimeMinutes"] = 0
                row["genres"] = []
            try:
                row["averageRating"] = ratings[row["imdb_id"]]["averageRating"]
                row["numVotes"] = ratings[row["imdb_id"]]["numVotes"]
            except:
                row["averageRating"] = 0
                row["numVotes"] = 0
            del row["plot_synopsis"]
            del row["split"]
            movies.append(row)
            json.dump(row, outfile)
            outfile.write("\n")
