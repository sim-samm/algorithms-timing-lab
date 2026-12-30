# algorithms-timing-lab

Four algorithms assignments in Python. Each one has me write the algorithm, test it, time it on growing inputs and compare the running times to the theory.

Built for CS 350 Algorithms and Complexity at Portland State, Fall 2024. Solo work.

## What's in it
| Folder | What it does |
|---|---|
| `bubble-vs-selection-sort-timing/` | Bubble sort and selection sort with pytest tests. Times them on random arrays of growing size, plots the timings on log axes and fits a linear regression to check the slope against the O(n²) theory |
| `merge-sort-timing/` | Non-recursive (bottom-up) merge sort, tested and timed the same way |
| `maze-generation-and-search/` | Builds a random n x n maze as an adjacency matrix, then finds a path with depth-first search. Prints the maze and the path, and reports what share of random mazes are solvable. Works |
| `longest-palindrome-brute-force-vs-dp/` | Longest palindromic substring, brute force against dynamic programming (a recursive memoized version is kept in the code too). Times both and plots them against string length |

The git history is kept from the original four repos, one run after another.

## Stack
- Python 3
- numpy
- pytest for the sorting tests
- matplotlib and scipy for the timing plots and regression

## Running it
```bash
pip install -r requirements.txt
```

Each folder's scripts run from inside that folder:

```bash
cd bubble-vs-selection-sort-timing
pytest                      # tests against numpy.sort
python gen_data.py          # writes the timings to text files
python sort_plots.py        # plots them
python linear_regression.py # fits the slope

cd ../maze-generation-and-search
python maze.py              # asks for size, runs, seed, display

cd ../longest-palindrome-brute-force-vs-dp
python longest_palindrome.py   # menu: brute force or dynamic program
python gen_data.py && python plot.py
```
`merge-sort-timing/` works the same way as the first folder (its `linear_regression.py` is a copy of the first one and uses the bubble sort timings pasted into it). Set `MPLBACKEND=Agg` to skip the plot windows.
