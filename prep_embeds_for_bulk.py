import json

with open("data/summaries.jsonl", "w") as outfile:

    with open("data/summaries.json") as f:
        summaries = json.load(f)

        for summary in summaries:
            l = {
                "instance": {
                    # remove any carriage returns
                    "content": summary["summary"].replace("\n", " ").replace("\r", ""),
                    "imdb_id": summary["imdb_id"],
                }
            }
            if l["instance"]["content"] == "":
                continue
            json.dump(l, outfile)
            outfile.write("\n")
