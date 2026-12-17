# Minimum Spanning Tree Blitz

Entry for the make.fun competition "Minimum Spanning Tree Blitz"
(slug: `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`,
deadline 2026-12-16 10:00 JST).

## Result

- Final rank: 2,990 / 10,421 entries, no prize (10 paid places, $2 total).
- Qualifying trial: 2,040 ms. The contender line (30th fastest, the cutoff
  for the timing heat) was 1,645 ms, so this entry did not reach the heat
  and has no final CPU-time score.
- Submission: `01a27a10-984f-76f9-af1c-51586768b05c`
  (2026-12-15 23:17 JST), commit `5442b7bf90cd518516554c5800fb83a12505c719`.

## Method

`main.py` (Python 3.13, standard library only) reads `/input/<id>.in` and
writes the MST weight (or `-1` if disconnected) to `/output/<id>.out`.

- Parsing: whitespace is translated to commas and the whole input is parsed
  as a JSON array with the C scanner `_json.make_scanner`, with a
  `map(int, data.split())` fallback for irregular input. This cut parse
  time by about 38% and total time by about 16% against `split` + `map(int)`
  on synthetic cases matching the hidden-test sizes.
- Dense graphs (`n <= 2000` and `4m >= n(n-1)`): heap-based Kruskal with
  early stop instead of sorting all edges.
- Sparse graphs: Kruskal sorting edge indices by weight
  (`order.sort(key=w.__getitem__)`), negative-size union-find inlined in
  `main()` so all hot variables are locals.

## Why it did not reach the prize line

Local layer profile on synthetic cases at the hidden-test sizes
(8 cases, 517,978 edges, median of 5 runs): parse 23%, sort 17%,
union-find loop 56% of total time. The remaining gap to the contender
line was 395 ms (2,040 ms vs 1,645 ms, a 19.4% cut needed), and the
dominant remaining cost is the Python-level per-edge union-find loop.
Closing the gap would require reducing that loop's work or moving it
into C-level operations, not further parse or sort tuning.

## License

MIT. See `LICENSE`.
