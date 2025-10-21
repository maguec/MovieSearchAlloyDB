default: help

##@ Utility
help:  ## Display this help
	@awk 'BEGIN {FS = ":.*##"; printf "\nUsage:\n  make \033[36m\033[0m\n"} /^[a-zA-Z_-]+:.*?##/ { printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2 } /^##@/ { printf "\n\033[1m%s\033[0m\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

prepjsonl: ## Generate the JSONl file for bulk embedding
		@echo "Generating the JSONl file for bulk embedding"
		@uv run gen_main_table.py

uploadjsonl: ## Upload JSONl file for bulk embedding
	@echo "Uploading the JSONL file to the bucket ${BUCKET_NAME}"
	@gsutil cp data/summaries.jsonl gs://${BUCKET_NAME}/summaries.jsonl

bulkembed: ## Generate the embedding files for bulk embedding
		@echo "Generating the embedding files for bulk embedding"
		@uv run run_batch_embed.py
