"""
Input Format:

processes = [
    {"arrival": 0, "priority": 0, "burst": 5, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 2, "priority": 0, "burst": 3, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 4, "priority": 0, "burst": 1, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 5, "priority": 0, "burst": 2, "quantum": 0, "algo_id": "cpu3"}
]

"""

def fcfs_cpu(processes):
    processes = sorted(processes, key=lambda x: x["arrival"])

    time = 0
    waiting_times = []
    turnaround_times = []
    context_switches = 0
    timeline = []
    prev_process = None

    for i, p in enumerate(processes):
        if time < p["arrival"]:
            timeline.append({"process": "IDLE", "start": time, "finish": p["arrival"]})
            time = p["arrival"]

        current_name = f"CPU0{i+1}"
        if prev_process is not None and prev_process != current_name:
            context_switches += 1
        prev_process = current_name

        start_time = time
        finish_time = time + p["burst"]

        waiting_times.append(start_time - p["arrival"])
        turnaround_times.append(finish_time - p["arrival"])

        timeline.append({"process": current_name, "start": start_time, "finish": finish_time})
        time = finish_time

    avg_waiting = sum(waiting_times) / len(waiting_times)
    avg_turnaround = sum(turnaround_times) / len(turnaround_times)
    throughput = len(processes) / time

    return {
        "algorithm": "FCFS_CPU",
        "avg_waiting_time": round(avg_waiting, 2),
        "avg_turnaround_time": round(avg_turnaround, 2),
        "throughput": round(throughput, 2),
        "context_switches": context_switches,
        "total_time": time,
        "timeline": timeline
    }
