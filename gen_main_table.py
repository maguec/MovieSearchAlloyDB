#!/usr/bin/env python

import csv
import json

movies = []
summaries = []

with open("data/summaries.jsonl", "w") as outfile:
    with open("data/movies.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["content"] = row["plot_synopsis"].replace("\n", " ").replace("\r", "")
            del row["plot_synopsis"]
            movies.append(row)
            json.dump(row, outfile)
            outfile.write("\n")
