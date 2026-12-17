import random
import subprocess
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

EXE = Path(__file__).resolve().parent / "sorting.exe"

def run_sort(algorithm, values):
    data = f"{algorithm}\n{len(values)}\n" + " ".join(map(str, values)) + "\n"
    result = subprocess.run([str(EXE)], input=data, text=True,
                            capture_output=True, check=True)
    steps = []
    duration = 0.0
    for line in result.stdout.splitlines():
        if line.startswith("TIME "):
            duration = float(line.split()[1])
        else:
            steps.append(list(map(int, line.split())))
    return steps, duration

def visualize(steps, algorithm):
    fig, ax = plt.subplots()
    bars = ax.bar(range(len(steps[0])), steps[0])
    ax.set_ylim(0, max(steps[0]) * 1.1)
    ax.set_xlabel("Index")
    ax.set_ylabel("Value")
    def update(i):
        for bar, value in zip(bars, steps[i]):
            bar.set_height(value)
            bar.set_color("green" if i == len(steps)-1 else "tab:blue")
        ax.set_title(f"{algorithm.title()} Sort | Swaps: {i}/{len(steps)-1}")
        return bars
    animation = FuncAnimation(fig, update, frames=len(steps), interval=150, repeat=False)
    plt.show()

def main():
    choice = input("1. Bubble Sort\n2. Selection Sort\nChoose: ").strip()
    if choice not in ("1", "2"):
        print("Invalid choice")
        return
    algorithm = "bubble" if choice == "1" else "selection"
    values = random.sample(range(1, 101), 20)
    steps, duration = run_sort(algorithm, values)
    print("Original:", values)
    print("Sorted:", steps[-1])
    print("Swaps:", len(steps)-1)
    print(f"C++ sorting time: {duration:.2f} microseconds")
    visualize(steps, algorithm)

if __name__ == "__main__":
    main()
