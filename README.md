# Sorting Algorithm Visualizer

A Python and C++ project that animates Bubble Sort and Selection Sort using Matplotlib. Python generates random values and communicates with a C++ executable through subprocess. C++ returns the array after each swap and measures sorting time separately from printing.

## Run locally

Install Python and a C++ compiler (g++), then run from this folder:

```sh
python -m pip install -r requirements.txt
g++ -std=c++17 -O2 sorting.cpp -o sorting.exe
python visualizer.py
```

Choose an algorithm from the terminal. A chart animates each swap. The terminal displays the sorted array, swap count and sorting time in microseconds. Timing excludes process startup, printing and animation; small-array measurements can vary.

## Files
- `sorting.cpp`: sorting algorithms and timing
- `visualizer.py`: subprocess communication and animation
- `requirements.txt`: Python dependency

The executable is built locally and excluded from Git.
