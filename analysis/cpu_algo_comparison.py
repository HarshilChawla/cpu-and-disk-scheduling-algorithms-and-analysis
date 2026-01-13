import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import textwrap
import random
import seaborn as sns

import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from algorithms.cpu_scheduling.fcfs import fcfs_cpu
from algorithms.cpu_scheduling.sjf import sjf_cpu
from algorithms.cpu_scheduling.srtf import srtf_cpu
from algorithms.cpu_scheduling.rr import rr_cpu
from algorithms.cpu_scheduling.npp import npp_cpu
from algorithms.cpu_scheduling.pp import pp_cpu

def get_cpu_process_input():
    print("=== CPU PROCESS INPUT ===")
    
    n = int(input("Enter the number of processes: "))
    quantum = float(input("Enter Time Quantum (same for all processes): "))
    
    processes = []

    for i in range(n):
        print(f"\nEnter details for Process CPU{i+1:02d}")
        arrival = float(input("\tArrival Time: "))
        burst = float(input("\tBurst Time: "))
        priority = int(input("\tPriority: "))

        process = {
            "arrival": arrival,
            "priority": priority,
            "burst": burst,
            "quantum": quantum,
            "process_id": f"CPU{i+1:02d}"
        }
        processes.append(process)

    print("\nProcess Table Successfully Created!\n")
    print("{:<10} {:<10} {:<10} {:<10} {:<10}".format("Process", "Arrival", "Burst", "Priority", "Quantum"))
    for i, p in enumerate(processes):
        print("{:<10} {:<10} {:<10} {:<10} {:<10}".format(f"CPU{i+1:02d}", p['arrival'], p['burst'], p['priority'], p['quantum']))

    return processes

def run_cpu_algorithms(processes):
    results = []

    algos = [
        fcfs_cpu,
        sjf_cpu,
        srtf_cpu,
        rr_cpu,
        pp_cpu,
        npp_cpu
    ]

    for algo in algos:
        output = algo(processes)
        result = {
            "Algorithm": output["algorithm"],
            "Avg Waiting Time(s)": output["avg_waiting_time"],
            "Avg Turnaround Time(s)": output["avg_turnaround_time"],
            "Throughput": output["throughput"],
            "Context Switches": output["context_switches"],
            "Total Time(s)": output["total_time"],
            "timeline": output["timeline"]
        }
        results.append(result)

    df = pd.DataFrame(results)
    return df, results

def display_results_table(df):
    dft = df.copy()
    dft = dft.drop(columns=["timeline"], errors="ignore")
    wrapped_values = []
    for row in dft.values:
        wrapped_row = [
            "\n".join(textwrap.wrap(str(x), width=18)) 
            for x in row
        ]
        wrapped_values.append(wrapped_row)

    wrapped_columns = [
        "\n".join(textwrap.wrap(str(col), width=18)) for col in dft.columns
    ]
    fig, ax = plt.subplots(figsize=(10, len(df) * 0.6 + 1))
    ax.axis('off') 

    table = ax.table(
        cellText=wrapped_values,
        colLabels=wrapped_columns,
        cellLoc='center',
        loc='center'
    )

    table.auto_set_font_size(False)
    table.set_fontsize(8)
    table.scale(1.1, 1.3)

    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(weight='bold', color='white')
            cell.set_facecolor('#333333')  
        else:
            if row % 2 == 0:
                cell.set_facecolor('#f2f2f2') 
            else:
                cell.set_facecolor('#ffffff')

    plt.title("CPU Scheduling Algorithms Performance Comparison", fontsize=14, weight='bold', pad=20)
    plt.tight_layout()
    plt.show()

def plot_correlation_heatmap(df):
    dft = df.copy().drop(columns=["Algorithm", "timeline", "Timeline"], errors="ignore")
    dft = dft.select_dtypes(include=[np.number])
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
    plt.title("Correlation Heatmap of CPU Scheduling Metrics", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.show()

    print("\nInsights:")
    print("- Positive correlation (red) means metrics tend to rise together.")
    print("- Negative correlation (blue) means when one improves, the other worsens.")
    print("- Use this to understand trade-offs between metrics like throughput vs waiting time.")


def statistical_analysis(df):
    dft = df.copy().drop(columns=["timeline"], errors="ignore")
    print("\n=== Insights ===\n")

    for metric in ["Avg Waiting Time(s)", "Avg Turnaround Time(s)", "Context Switches"]:
        best_idx = dft[metric].idxmin() if "Throughput" not in metric else dft[metric].idxmax()
        best_algo = dft.loc[best_idx, "Algorithm"]
        best_val = dft.loc[best_idx, metric]
        print(f"- {best_algo} performs best for {metric} ({best_val:.3f}).")

    print("\nOverall correlation between metrics:")
    print(dft.corr(numeric_only=True).round(2))
    plot_correlation_heatmap(df)

def weighted_scoring(df):
    print("\n=== Weighted Scoring Analysis ===")
    w_wait = float(input("Weight for Avg Waiting Time: "))
    w_turn = float(input("Weight for Avg Turnaround Time: "))
    w_thru = float(input("Weight for Throughput: "))
    w_ctx  = float(input("Weight for Context Switches: "))
    w_time = float(input("Weight for Total Time: "))

    weights = np.array([w_wait, w_turn, w_thru, w_ctx, w_time])
    weights = weights / weights.sum()

    dft = df.copy().drop(columns=["timeline"], errors="ignore")
    dft["Norm Waiting"] = 1 / (dft["Avg Waiting Time(s)"] + 1)
    dft["Norm Turnaround"] = 1 / (dft["Avg Turnaround Time(s)"] + 1)
    dft["Norm Throughput"] = dft["Throughput"]
    dft["Norm Context"] = 1 / (dft["Context Switches"] + 1)
    dft["Norm Total"] = 1 / (dft["Total Time(s)"] + 1)

    metrics = dft[["Norm Waiting","Norm Turnaround","Norm Throughput","Norm Context","Norm Total"]].values
    dft["Weighted Score"] = np.dot(metrics, weights)
    dft = dft.sort_values("Weighted Score", ascending=False)

    print("\nAlgorithm Ranking by Weighted Score:\n")
    print(dft[["Algorithm","Weighted Score"]].to_string(index=False))
    print(f"\nBest (User Weighted): {dft.iloc[0]['Algorithm']}\n")
    return dft

def nlp_weighted_recommender(df):
    print("\n=== NLP-Based Weighted Recommendation ===")
    user_input = input("Describe your workload: ").lower()

    algorithm_bias_map = {
        "priority": {
            "PRIORITY_PREEMPTIVE_CPU": 9,
            "PRIORITY_NON_PREEMPTIVE_CPU": 8
        },
        "real time": {
            "SRTF_CPU": 10,
            "PP_CPU": 7
        },
        "interactive": {
            "RR_CPU": 10,
            "SRTF_CPU": 5
        },
        "fair": {
            "RR_CPU": 9
        },
        "background": {
            "FCFS_CPU": 9,
            "SJF_CPU": 7
        },
        "short": {
            "SJF_CPU": 10,
            "SRTF_CPU": 8
        },
        "burst": {
            "SJF_CPU": 8
        },
        "throughput": {
            "SRTF_CPU": 10,
            "SJF_CPU": 8
        },
        "long": {
            "FCFS_CPU": 8
        },
        "low overhead": {
            "FCFS_CPU": 10
        },
        "high load": {
            "SRTF_CPU": 9,
            "RR_CPU": 7
        },
        "deadline": {
            "SRTF_CPU": 10
        }
    }

    metric_weight_map = {
        "priority":   {"context": 8, "turnaround": 6},
        "real time":  {"turnaround": 10, "total": 9},
        "interactive":{"throughput": 9, "context": 7},
        "background": {"total": 9, "waiting": 7},
        "short":      {"waiting": 10, "turnaround": 9},
        "burst":      {"waiting": 8, "turnaround": 7},
        "throughput": {"throughput": 10, "context": 4},
        "fair":       {"context": 10},
        "overhead":   {"context": 10},
        "low overhead": {"context": 10},
        "deadline":   {"turnaround": 10, "total": 8},
        "high load":  {"throughput": 9}
    }

    detected = False
    for key in list(algorithm_bias_map.keys()) + list(metric_weight_map.keys()):
        if key in user_input:
            detected = True
            break

    if not detected:
        print("\nInput does not match known workload categories. Please try again.\n")
        return nlp_weighted_recommender(df)

    algo_bias = {algo: 0 for algo in df["Algorithm"]}
    for key, mapping in algorithm_bias_map.items():
        if key in user_input:
            for algo, score in mapping.items():
                if algo in algo_bias:
                    algo_bias[algo] += score

    base = {"waiting": 1, "turnaround": 1, "throughput": 1, "context": 1, "total": 1}
    for key, mapping in metric_weight_map.items():
        if key in user_input:
            for metric, score in mapping.items():
                base[metric] += score

    weights = np.array(list(base.values()), dtype=float)
    weights = weights / weights.sum()

    dft = df.copy().drop(columns=["timeline"], errors="ignore")
    dft["Norm Waiting"] = 1 / (dft["Avg Waiting Time(s)"] + 1)
    dft["Norm Turnaround"] = 1 / (dft["Avg Turnaround Time(s)"] + 1)
    dft["Norm Throughput"] = dft["Throughput"]
    dft["Norm Context"] = 1 / (dft["Context Switches"] + 1)
    dft["Norm Total"] = 1 / (dft["Total Time(s)"] + 1)

    metrics = dft[["Norm Waiting","Norm Turnaround","Norm Throughput","Norm Context","Norm Total"]].values
    metric_scores = np.dot(metrics, weights)

    final_scores = []
    for i, row in dft.iterrows():
        algo = row["Algorithm"]
        final_scores.append(metric_scores[i] + algo_bias.get(algo, 0))

    dft["Weighted Score"] = final_scores
    dft = dft.sort_values("Weighted Score", ascending=False)

    print("\nAlgorithm Ranking:\n")
    print(dft[["Algorithm","Weighted Score"]].to_string(index=False))
    print(f"\nRecommended: {dft.iloc[0]['Algorithm']}")
    
def plot_cpu_gantt(all_results):
    colors = {}

    colors["IDLE"] = (0.1, 0.1, 0.1)

    for result in all_results:
        for seg in result["timeline"]:
            p = seg["process"]
            if p not in colors:
                colors[p] = (random.random(), random.random(), random.random())

    fig, ax = plt.subplots(figsize=(14, 6))

    for i, result in enumerate(all_results):
        algo = result["Algorithm"]
        timeline = result["timeline"]

        for seg in timeline:
            p = seg["process"]
            start, finish = seg["start"], seg["finish"]

            ax.barh(
                y=i,
                width=finish - start,
                left=start,
                color=colors[p],
                edgecolor='black',
                height=0.4,
                alpha=0.9 if p != "IDLE" else 0.6   
            )

            if p != "IDLE":
                ax.annotate(
                    p,
                    xy=((start + finish) / 2, i),
                    ha='center',
                    va='center',
                    color='white',
                    fontsize=8,
                    weight='bold'
                )

    ax.set_yticks(range(len(all_results)))
    ax.set_yticklabels([r["Algorithm"] for r in all_results], fontsize=9, weight='bold')
    ax.set_xlabel("Time", fontsize=11, weight='bold')
    ax.set_ylabel("Algorithm", fontsize=11, weight='bold')
    ax.set_title("CPU Scheduling Algorithms – Comparative Gantt Chart",
                 fontsize=13, weight='bold', pad=15)

    ax.grid(True, axis='x', linestyle='--', alpha=0.4)
    plt.tight_layout()
    plt.show()

def view_analysis(df):
    while True:
        print("\n=== ANALYSIS MENU ===")
        print("1. Statistical Insights")
        print("2. Weighted Scoring (User-defined)")
        print("3. NLP-Based Weighted Recommendation")
        print("4. Exit Analysis Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            statistical_analysis(df)
        elif choice == "2":
            weighted_scoring(df)
        elif choice == "3":
            nlp_weighted_recommender(df)
        elif choice == "4":
            print("\nReturning to CPU Comparison Menu...\n")
            break
        else:
            print("Invalid choice. Please enter 1–4.")

def cpu_comparison_menu(df, full_results):
    while True:
        print("\n=== CPU SCHEDULING ANALYSIS MENU ===")
        print("1. View Comparison Table")
        print("2. View Analysis & Insights")
        print("3. View Comparative Gantt Chart")
        print("4. Exit to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n=== Displaying Comparison Table ===\n")
            display_results_table(df)

        elif choice == "2":
            print("\n=== Opening Analysis & Insights Menu ===\n")
            view_analysis(df)

        elif choice == "3":
            print("\n=== Displaying Comparative Gantt Chart ===\n")
            plot_cpu_gantt(full_results)

        elif choice == "4":
            print("\nReturning to main menu...\n")
            break

        else:
            print("Invalid choice. Please enter 1-4.")
