# Learning from results

Only when the user provides data. Never invent a metric.

## Input

A CSV or table, ideally with: `reel_id, published_at, topic, framework, hook_variant, duration_s, views, reach, avg_watch_time_s, shares, saves, likes, comments, profile_visits, follows, link_clicks, leads`.
Only `reel_id` and `views` are required for the tool; the more columns, the more ratios.

## Check first

- Say which metrics are missing.
- Compare comparable observation windows (24 h, 72 h, 7 days).
- Flag small samples, sponsored posts, exceptional events.
- Correlation is not causation; no promise of gains.

## Run the tool (optional)

```
python tools/analyze.py my-reels.csv
```

It prints, per Reel: **views as a multiple of the account's own median** (a 3× post beat its normal day; under 1.5× is a normal day), plus shares/reach, saves/reach, follows/profile visits when the columns exist. With fewer than 5 posts it says the sample is too small to conclude anything.

## Learning loop

1. Segment by topic, hook family, structure, length, format.
2. Spot trends without over-reading one Reel.
3. Describe what seems to have worked, confounders, uncertainty.
4. Write **3 testable hypotheses**, one major variable per test.
5. Prepare the next brief and its success measure.
6. Keep a test log: date · hypothesis · variant · metric · result · decision.

## Priorities

Match KPIs to the goal. Reach is not qualified followers; comments are not conversions. Do not maximise a vanity metric alone.

## Output

Factual summary · comparison table · 3 hypotheses · a 7-day publish/test plan · data to collect next.
