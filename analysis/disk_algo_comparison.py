import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import textwrap
import random
import seaborn as sns

import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from algorithms.disk_scheduling.fcfs import fcfs_disk
from algorithms.disk_scheduling.sstf import sstf_disk
from algorithms.disk_scheduling.scan import scan_disk
from algorithms.disk_scheduling.look import look_disk
from algorithms.disk_scheduling.cscan import cscan_disk
from algorithms.disk_scheduling.clook import clook_disk

def get_disk_input():
    print("=== DISK SCHEDULING INPUT ===")

    initial_head = int(input("Enter Initial Head Position: "))
    disk_size = int(input("Enter Disk Size: "))
    direction = input("Enter Initial Direction (left/right): ").lower()

    n = int(input("Enter number of disk requests: "))
    requests = []

    for i in range(n):
        cylinder = int(input(f"Enter cylinder for Request R{i+1:02d}: "))
        requests.append(cylinder)

    print("\nDisk Request Table Successfully Created!\n")
    print("{:<10} {:<10}".format("Request", "Cylinder"))
    for i, cyl in enumerate(requests):
        print("{:<10} {:<10}".format(f"R{i+1:02d}", cyl))

    print("\nInitial Head Position:", initial_head)
    print("Disk Size:", disk_size)
    print("Direction:", direction)

    disk_data = {
        "initial_head": initial_head,
        "requests": requests,
        "direction": direction,
        "disk_size": disk_size,
        "algo_id": "disk6"
    }

    return disk_data

def run_disk_algorithms(disk_data):
    requests = disk_data["requests"]
    initial_head = disk_data["initial_head"]
    direction = disk_data["direction"]
    disk_size = disk_data["disk_size"]

    algos = [
        fcfs_disk,
        sstf_disk,
        scan_disk,
        cscan_disk,
        look_disk,
        clook_disk
    ]

    results = []

    for algo in algos:
        out = algo(disk_data)
        result = {
            "Algorithm": out["algorithm"],
            "Total Head Movement": out["total_head_movement"],
            "Avg Seek Time": out["avg_seek_time"],
            "Throughput": out["throughput"],
            "Direction Changes": out["direction_changes"],
            "Track Sequence": out["track_sequence"]
        }
        results.append(result)

    df = pd.DataFrame(results)
    return df, results

def display_disk_results_table(df):
    dft = df.copy().drop(columns=["Track Sequence"], errors="ignore")
    wrapped_values = []
    for row in dft.values:
        wrapped_values.append(["\n".join(textwrap.wrap(str(x), width=18)) for x in row])

    wrapped_columns = ["\n".join(textwrap.wrap(str(col), width=18)) for col in dft.columns]

    fig, ax = plt.subplots(figsize=(10, len(dft) * 0.6 + 1))
    ax.axis("off")

    table = ax.table(
        cellText=wrapped_values,
        colLabels=wrapped_columns,
        cellLoc="center",
        loc="center"
    )

    table.auto_set_font_size(False)
    table.set_fontsize(8)
    table.scale(1.1, 1.3)

    for (r, c), cell in table.get_celld().items():
        if r == 0:
            cell.set_facecolor("#333333")
            cell.set_text_props(color="white", weight="bold")
        elif r % 2 == 0:
            cell.set_facecolor("#f2f2f2")
        else:
            cell.set_facecolor("white")

    plt.title("Disk Scheduling Algorithms – Performance Comparison", fontsize=14, weight="bold")
    plt.tight_layout()
    plt.show()

def disk_correlation_heatmap(df):
    dft = df.copy().drop(columns=["Track Sequence", "Algorithm"], errors="ignore")
    corr = dft.corr(numeric_only=True)

    plt.figure(figsize=(8, 6))
    sns.heatmap(
        corr,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
        square=True,
        cbar_kws={"shrink": 0.7}
    )
    plt.title("Disk Scheduling Metrics – Correlation Heatmap", fontsize=13, weight="bold")
    plt.tight_layout()
    plt.show()

def disk_statistical_insights(df):
    print("\n=== DISK INSIGHTS ===\n")

    metrics = [
        "Total Head Movement",
        "Avg Seek Time",
        "Throughput",
        "Direction Changes"
    ]

    for m in metrics:
        if m == "Throughput":
            idx = df[m].idxmax()
        else:
            idx = df[m].idxmin()

        algo = df.loc[idx, "Algorithm"]
        val = df.loc[idx, m]
        print(f"- {algo} performs best for {m} ({val}).")

    print("\nCorrelation Table:")
    print(df.drop(columns=["Track Sequence", "Algorithm"], errors="ignore").corr(numeric_only=True).round(2))

    disk_correlation_heatmap(df)

def disk_weighted_scoring(df):
    print("\n=== Disk Weighted Scoring ===")
    w_movement = float(input("Weight for Total Head Movement: "))
    w_seek = float(input("Weight for Avg Seek Time: "))
    w_throughput = float(input("Weight for Throughput: "))
    w_direction = float(input("Weight for Direction Changes: "))

    weights = np.array([w_movement, w_seek, w_throughput, w_direction])
    weights = weights / weights.sum()

    dft = df.copy().drop(columns=["Track Sequence"], errors="ignore")
    dft["Norm Move"] = 1 / (dft["Total Head Movement"] + 1)
    dft["Norm Seek"] = 1 / (dft["Avg Seek Time"] + 1)
    dft["Norm Throughput"] = dft["Throughput"]
    dft["Norm Direction"] = 1 / (dft["Direction Changes"] + 1)

    metrics = dft[["Norm Move", "Norm Seek", "Norm Throughput", "Norm Direction"]].values
    dft["Weighted Score"] = np.dot(metrics, weights)

    dft = dft.sort_values("Weighted Score", ascending=False)

    print("\nDisk Algorithm Ranking:\n")
    print(dft[["Algorithm", "Weighted Score"]].to_string(index=False))
    print("\nBest Algorithm:", dft.iloc[0]["Algorithm"])

def disk_nlp_recommender(df):
    print("\n=== NLP-Based Disk Recommendation ===")
    user_input = input("Describe your workload: ").lower()

    keyword_bias = {
        "random": {"sstf": 12},
        "sequential": {"scan": 12, "look": 12},
        "circular": {"cscan": 15, "clook": 15},
        "uniform": {"cscan": 10},
        "real time": {"sstf": 15},
        "heavy": {"cscan": 10, "clook": 10},
        "balanced": {"scan": 10, "look": 10},
        "minimum movement": {"sstf": 15},
        "min movement": {"sstf": 15},
        "predictable": {"scan": 12},
        "minimal direction": {"look": 15, "clook": 15},
        "fair": {"cscan": 12, "clook": 12},
        "starvation": {"scan": 10}
    }

    matched = False
    for k in keyword_bias:
        if k in user_input:
            matched = True
            break

    if not matched:
        print("\nNo matching keywords detected. Try again.\n")
        return disk_nlp_recommender(df)

    bias = {algo.lower(): 0 for algo in df["Algorithm"]}

    for k, algos in keyword_bias.items():
        if k in user_input:
            for algo, score in algos.items():
                for name in bias:
                    if algo in name:
                        bias[name] += score

    dft = df.copy()

    dft["Weighted Score"] = [
        1/(row["Total Head Movement"]+1)
        + 1/(row["Avg Seek Time"]+1)
        + row["Throughput"]
        + 1/(row["Direction Changes"]+1)
        + bias[row["Algorithm"].lower()]
        for _, row in dft.iterrows()
    ]

    dft = dft.sort_values("Weighted Score", ascending=False)

    print("\nRecommended Algorithm:", dft.iloc[0]["Algorithm"])

def plot_disk_linechart(results, disk_data):
    disk_size = disk_data["disk_size"]
    plt.figure(figsize=(14, 6))

    for r in results:
        algo = r["Algorithm"]
        seq = r["Track Sequence"]
        steps = list(range(len(seq)))

        plt.plot(
            steps,
            seq,
            marker='o',
            linewidth=2,
            markersize=6,
            label=algo
        )

    plt.xlabel("Movement Step", fontsize=11, weight="bold")
    plt.ylabel("Cylinder Number", fontsize=11, weight="bold")
    plt.title("Disk Scheduling Algorithms - Head Movement Line Chart", fontsize=13, weight="bold")
    plt.ylim(0, disk_size)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.show()


def disk_analysis_menu(df):
    while True:
        print("\n=== DISK ANALYSIS MENU ===")
        print("1. Statistical Insights")
        print("2. Correlation Heatmap")
        print("3. NLP-Based Recommendation")
        print("4. Return")

        ch = input("Enter choice: ")

        if ch == "1":
            disk_statistical_insights(df)
        elif ch == "2":
            disk_correlation_heatmap(df)
        elif ch == "3":
            disk_nlp_recommender(df)
        elif ch == "4":
            break
        else:
            print("Invalid choice.")


def disk_menu(df, full_results, disk_data):
    while True:
        print("\n=== DISK SCHEDULING MENU ===")
        print("1. View Comparison Table")
        print("2. Weighted Scoring")
        print("3. View Analysis & Insights")
        print("4. View Head Movement Plot")
        print("5. Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            display_disk_results_table(df)
        elif ch == "2":
            disk_weighted_scoring(df)
        elif ch == "3":
            disk_analysis_menu(df)
        elif ch == "4":
            plot_disk_linechart(full_results, disk_data)
        elif ch == "5":
            break
        else:
            print("Invalid choice.")
