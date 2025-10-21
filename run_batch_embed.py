import vertexai
import os
import sys

from vertexai.preview import language_models

PROJECT_ID = os.getenv("GOOGLE_PROJECT")
LOCATION = os.getenv("GOOGLE_REGION")
BUCKET_NAME = os.getenv("BUCKET_NAME")
MODEL_ID = "text-embedding-004"

config = [PROJECT_ID, LOCATION, BUCKET_NAME, MODEL_ID]
if all(item != "" for item in config):
    print("All ENV vars set")
else:
    print("set env vars")
    sys.exit(1)


vertexai.init(project=PROJECT_ID, location=LOCATION)
input_uri = "gs://{}/summaries.jsonl".format(BUCKET_NAME)
output_uri = "gs://{}/out-summaries.jsonl".format(BUCKET_NAME)

textembedding_model = language_models.TextEmbeddingModel.from_pretrained(MODEL_ID)

batch_prediction_job = textembedding_model.batch_predict(
    dataset=[input_uri],
    destination_uri_prefix=output_uri,
)
print(batch_prediction_job.display_name)
print(batch_prediction_job.resource_name)
print(batch_prediction_job.state)
# JobState.JOB_STATE_SUCCEEDED
