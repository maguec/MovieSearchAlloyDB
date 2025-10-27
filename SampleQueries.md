# Find a Movie

```sql
SELECT
  id,
  title,
  average_rating,
  year,
  embedding <=> embedding(
    model_id => 'text-embedding-004',
    content => 'Huge robotic Jagers fight Kaiju that swim up from the bottom of the ocean'
  )::vector AS distance
FROM
  movies
ORDER BY
  distance ASC
LIMIT 5;
```


# Find a Movie with some constraints
```sql
SELECT
  id,
  title,
  average_rating,
  year,
  embedding <=> embedding(
    model_id => 'text-embedding-004',
    content => 'Russian and German snipers battle it out in the cold during WWII'
  )::vector AS distance
FROM
  movies WHERE year < 2005 AND average_rating > 7.2
ORDER BY
  distance ASC
LIMIT 5;
```

# Find a Movie Like another one

## Check the original movie
```sql
SELECT
  id,
  title,
  average_rating,
  year
FROM movies
WHERE id = 'tt0330802';
```


## Check the original movie
```sql
SELECT
  "m2"."id",
  "m2"."title",
  "m2"."average_rating",
  "m2"."year",
  1 - ("m1"."embedding" <#> "m2"."embedding") AS "distance"
  FROM
    "movies" AS "m1"
  JOIN
    "movies" AS "m2"
  ON
    "m1"."id" = 'tt0330802'
    AND "m2"."id" != 'tt0330802'
  ORDER BY
    "distance" DESC
  LIMIT
    5;
```
