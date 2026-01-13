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

from algorithms.disk_scheduling.fcfs import fcfs_disk
from algorithms.disk_scheduling.sstf import sstf_disk
from algorithms.disk_scheduling.scan import scan_disk
from algorithms.disk_scheduling.look import look_disk
from algorithms.disk_scheduling.cscan import cscan_disk
from algorithms.disk_scheduling.clook import clook_disk

from analysis.cpu_algo_comparison import get_cpu_process_input
from analysis.cpu_algo_comparison import run_cpu_algorithms
from analysis.cpu_algo_comparison import display_results_table
from analysis.cpu_algo_comparison import plot_correlation_heatmap
from analysis.cpu_algo_comparison import statistical_analysis
from analysis.cpu_algo_comparison import weighted_scoring
from analysis.cpu_algo_comparison import nlp_weighted_recommender
from analysis.cpu_algo_comparison import cpu_comparison_menu
from analysis.cpu_algo_comparison import view_analysis

from analysis.disk_algo_comparison import get_disk_input
from analysis.disk_algo_comparison import run_disk_algorithms
from analysis.disk_algo_comparison import display_disk_results_table
from analysis.disk_algo_comparison import disk_correlation_heatmap
from analysis.disk_algo_comparison import disk_statistical_insights
from analysis.disk_algo_comparison import disk_weighted_scoring
from analysis.disk_algo_comparison import disk_nlp_recommender
from analysis.disk_algo_comparison import plot_disk_linechart
from analysis.disk_algo_comparison import disk_analysis_menu
from analysis.disk_algo_comparison import disk_menu

def main_menu():
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. CPU Scheduling Algorithms")
        print("2. Disk Scheduling Algorithms")
        print("3. Exit Program")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n=== CPU SCHEDULING SELECTED ===")
            processes = get_cpu_process_input()
            cpu_df, cpu_results = run_cpu_algorithms(processes)
            cpu_comparison_menu(cpu_df, cpu_results)

        elif choice == "2":
            print("\n=== DISK SCHEDULING SELECTED ===")
            disk_data = get_disk_input()
            disk_df, disk_results = run_disk_algorithms(disk_data)
            disk_menu(disk_df, disk_results, disk_data)

        elif choice == "3":
            print("\nExiting Program...\n")
            break

        else:
            print("Invalid choice.")

main_menu()