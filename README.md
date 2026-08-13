# Semantic Movie Search

This example code show how to use Semantic Search to find movies.

## Prerequisites

[uv](https://docs.astral.sh/uv/getting-started/installation/)
[postgres client](https://www.tigerdata.com/blog/how-to-install-psql-on-mac-ubuntu-debian-windows)

## Setup

### Create and env file

```bash
cp env.sample .env
# edit the file
source .env
```

### Setup datafile

```bash
cd data
xz -d with-embeds.jsonl.xz
cd ..
```

### Create the target database

Env vars should be set so
```bash
psql posgres
create database movies
\q
```

### Upload the data

```bash
uv run data_loader.py
```


### Run the front end


```bash
cd webapp
uv run rio run
```



[Queries](./SampleQueries.md)
