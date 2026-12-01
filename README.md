# BloodLink

A regional blood-unit sharing planner built with Streamlit.
CPSC 335 Algorithm Engineering final project, CSUF. All data is simulated.

BloodLink helps a regional blood center answer questions like: which unit is
this barcode, which units expire first, what fits in the courier's cooler,
which hospitals can we still reach if a road closes, and what is the shortest
delivery tour.

## Quick start

```
cd BloodLink
pip install -r requirements.txt
streamlit run app.py            # or: python -m streamlit run app.py
python check_project.py         # parts passed + rules check
python main.py --demo           # every part printed in the terminal
python -m pytest tests          # public tests
```

## What each part does

All algorithms live in `BloodLink/core.py`, written without Python's built-in
shortcuts (`sorted`, `heapq`, `bisect`, `re`, `str.find`, and similar).

| Part | Function(s) | Used for |
|---|---|---|
| 1 | `build_index` | Hash-table lookup by barcode; reports duplicate barcodes |
| 2 | `merge_sort`, `lower_bound` | Sort units and binary-search them |
| 3 | `MinHeap` | Priority queue: soonest expiry, then O-negative, then most patients helped |
| 4 | `greedy_select` | Fast cooler packing by value per slot |
| 5 | `dp_select` | Optimal 0/1 knapsack cooler packing (weight = cooler slots, value = patients helped) |
| 6 | `bfs_reachable`, `dijkstra`, `mst_kruskal` | Reachability with a blocked road, fastest routes, cheapest backbone network |
| 7 | `kmp_search` | Scan label messages for recall keywords (`LOT A7731`, `LOT C1209`) |
| 8 | `tour_brute_force`, `tour_heuristic` | Exact vs. heuristic delivery tour |

## App tabs

Records & lookup, Sort & search, Priority queue, Greedy vs DP,
Routes & network, Text scan, Route optimizer, Speed report.

## Project layout

```
BloodLink/
  core.py            algorithm engine (the graded work)
  app.py             Streamlit GUI, one tab per part
  theme.py, glue.py  data mapping and helpers (given, do not edit)
  main.py            terminal demo
  check_project.py   self-check and rules scan
  tests/             public tests
  data/units.json    simulated data: 31 units, 18 places, 37 courier links
REPORT_TEMPLATE.md   report outline
AI_LOG.md            log of AI assistance
```

## Team

| Person | Parts |
|---|---|
| Aidan | 1, 2, 3, 7 |
| Bryan | 4, 5, 6 |
| Both | 8, report, deployment, presentation |
