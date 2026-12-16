from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def read_series(path):
    delimiter = ";" if path.suffix.lower() == ".csv" else None
    with path.open(encoding="utf-8-sig") as file:
        header = file.readline().strip().split(delimiter)
        data = np.loadtxt(file, delimiter=delimiter, ndmin=2)
    for index, name in enumerate(header[1:], start=1):
        yield f"{path.stem} · {name}", data[:, 0], data[:, index]


def plot_sources(paths, output_dir):
    series = [column for path in paths for column in read_series(path)]
    for name, xscale, yscale in [
        ("linear", "linear", "linear"),
        ("semilog", "log", "linear"),
        ("loglog", "log", "log"),
    ]:
        fig, ax = plt.subplots(figsize=(12, 7), layout="constrained")
        for label, x, y in series:
            valid = np.isfinite(x) & np.isfinite(y)
            if xscale == "log":
                valid &= x > 0
            if yscale == "log":
                valid &= y > 0
            if valid.any():
                ax.plot(x[valid], y[valid], label=label, linewidth=1.1)
        ax.set(xscale=xscale, yscale=yscale, xlabel="Время, ч", ylabel="Значение ряда")
        ax.grid(True, which="both", alpha=0.25)
        ax.legend(loc="upper left", bbox_to_anchor=(1, 1), fontsize=8)
        fig.savefig(output_dir / f"lab07_bonus_{name}.png", dpi=150)
        plt.close(fig)


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    inputs = sorted(path for path in folder.glob("data_*") if path.suffix in {".csv", ".dat"})
    plot_sources(inputs, folder)
