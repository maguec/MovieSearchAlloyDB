##########################################################
## Don't Use
##########################################################

from google import genai
from google.genai import types
import os, sys, json

print("No longer needed")
sys.exit()

EMBED_MODEL = "text-embedding-004"

if os.getenv("GEMINI_API_KEY") is None:
    print("Please set your GEMINI_API_KEY environment variable")
    sys.exit(1)

if os.path.exists("data/embedded.json"):
    print("Embedding file already exists, skipping")
    sys.exit()


embeds = []

line = 1
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
with open("data/summaries.json") as f:
    summaries = json.load(f)
    for summary in summaries:
        try:
            embed = client.models.embed_content(
                model=EMBED_MODEL,
                contents=summary["summary"],
                config=types.EmbedContentConfig(task_type="SEMANTIC_SIMILARITY"),
            )
            outline = {
                "imdb_id": summary["imdb_id"],
                "embedding": embed.embeddings[0].values,
            }
            embeds.append(outline)
        except Exception as e:
            print(e, line)
        line += 1

with open("data/embedded.json", "w") as f:
    json.dump(embeds, f)
