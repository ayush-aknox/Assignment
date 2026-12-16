"""
Load student exam scores from student_performance.csv (same folder as this script),
calculate averages, and plot bar charts.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # saves to a file; remove this line and use plt.show() for a pop-up window
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE / "student_performance.csv"
SUBJECTS = ["math score", "reading score", "writing score"]


def main():
    df = pd.read_csv(CSV_PATH)
    df[SUBJECTS] = df[SUBJECTS].apply(pd.to_numeric, errors="coerce")
    df = df.dropna(subset=SUBJECTS)

    # Averages
    subject_avg = df[SUBJECTS].mean()
    overall_avg = subject_avg.mean()
    prep_avg = df.groupby("test preparation course")[SUBJECTS].mean()

    print(f"Students: {len(df)}\n")
    print("Average score per subject:")
    print(subject_avg.round(2).to_string(), "\n")
    print(f"Overall average (all subjects): {overall_avg:.2f}\n")
    print("Average by test preparation course:")
    print(prep_avg.round(2))

    # Charts
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6))
    labels = [s.replace(" score", "").title() for s in SUBJECTS]

    # 1) Average per subject
    bars = ax1.bar(labels, subject_avg.values, color=["seagreen", "salmon", "steelblue"])
    ax1.bar_label(bars, fmt="%.1f", padding=3)
    ax1.axhline(overall_avg, color="black", linestyle="--", linewidth=1.2,
                label=f"Overall avg: {overall_avg:.1f}")
    ax1.set_title("Average Score by Subject")
    ax1.set_ylabel("Average score")
    ax1.set_ylim(0, 100)
    ax1.legend()

    # 2) Average by test preparation course
    prep_avg.columns = labels
    prep_avg.T.plot(kind="bar", ax=ax2, color=["salmon", "seagreen"], rot=0)
    for container in ax2.containers:
        ax2.bar_label(container, fmt="%.1f", padding=3)
    ax2.set_title("Average Score by Test Prep Course")
    ax2.set_ylabel("Average score")
    ax2.set_ylim(0, 100)
    ax2.legend(title="Test prep")

    plt.tight_layout()
    out = HERE / "student_scores.png"
    plt.savefig(out, dpi=150)
    print(f"\nChart saved to {out.name}")


if __name__ == "__main__":
    main()
