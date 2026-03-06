# ST5008CEM - Programming for Developers (DSA Assignment)

This repository contains Python solutions and mini-apps for a Data Structures and Algorithms assignment.

## Repository Contents

- `Q1a.py`  
  Maximum collinear points from a list of 2D coordinates.

- `Q1b.py`  
  Word-break style keyword segmentation with memoized backtracking.

- `Q2.py`  
  Maximum path sum in a binary tree (hydropower cascade interpretation).

- `Q3.py`  
  Maximum stock-trading profit with at most `k` transactions (dynamic programming).

- `Q4.py`  
  Greedy hourly energy allocation across districts from multiple power sources.

- `Q5a.py`  
  GUI tourist itinerary planner (Greedy vs Brute Force) with map plotting.

- `Q5b.py`  
  GUI weather collector comparing sequential vs parallel API fetching.

- `Q6.py`  
  Safest-path computation using Dijkstra with `-log(probability)` edge weights.

## Requirements

- Python 3.9+ recommended
- For GUI/data-visual scripts (`Q5a.py`, `Q5b.py`):
  - `requests`
  - `matplotlib`
  - `tkinter` (usually included with Python on Windows)

Install dependencies:

```bash
pip install requests matplotlib
```

## How to Run

Run any script directly:

```bash
python Q1a.py
python Q1b.py
python Q2.py
python Q3.py
python Q4.py
python Q5a.py
python Q5b.py
python Q6.py
```

## Notes

- `Q1a.py`, `Q1b.py`, `Q2.py`, and `Q3.py` include built-in test/demo runners.
- `Q5b.py` calls the OpenWeather API using a hardcoded API key. Replace with your own key if needed.
- Some console symbols in outputs (arrows/line drawing) may appear differently depending on terminal encoding.
