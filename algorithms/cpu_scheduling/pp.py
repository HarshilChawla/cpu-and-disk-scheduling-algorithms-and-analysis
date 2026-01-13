"""
Input Format:

processes = [
    {"arrival": 0, "priority": 0, "burst": 5, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 2, "priority": 0, "burst": 3, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 4, "priority": 0, "burst": 1, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 5, "priority": 0, "burst": 2, "quantum": 0, "algo_id": "cpu3"}
]

"""

def pp_cpu(processes):

    n = len(processes)
    remaining = [p["burst"] for p in processes]
    complete = 0
    time = 0
    waiting_times = [0] * n
    turnaround_times = [0] * n
    finish_times = [0] * n
    context_switches = 0
    prev_process = -1
    timeline = []

    while complete < n:
        idx = -1
        best_priority = float("inf")
        for i in range(n):
            if processes[i]["arrival"] <= time and remaining[i] > 0:
                if processes[i]["priority"] < best_priority:
                    best_priority = processes[i]["priority"]
                    idx = i

        if idx == -1:
            if not timeline or timeline[-1]["process"] != "IDLE":
                timeline.append({"process": "IDLE", "start": time, "finish": None})
            time += 1
            continue

        if timeline and timeline[-1]["process"] == "IDLE" and timeline[-1]["finish"] is None:
            timeline[-1]["finish"] = time

        if prev_process != -1 and prev_process != idx:
            context_switches += 1
            if timeline and timeline[-1]["finish"] is None:
                timeline[-1]["finish"] = time

        if prev_process != idx:
            timeline.append({"process": f"CPU0{idx + 1}", "start": time, "finish": None})

        prev_process = idx
        remaining[idx] -= 1
        time += 1

        if remaining[idx] == 0:
            complete += 1
            finish_times[idx] = time
            turnaround_times[idx] = time - processes[idx]["arrival"]
            waiting_times[idx] = turnaround_times[idx] - processes[idx]["burst"]
            if timeline and timeline[-1]["finish"] is None:
                timeline[-1]["finish"] = time

    avg_waiting = sum(waiting_times) / n
    avg_turnaround = sum(turnaround_times) / n
    throughput = n / time

    return {
        "algorithm": "PRIORITY_PREEMPTIVE_CPU",
        "avg_waiting_time": round(avg_waiting, 2),
        "avg_turnaround_time": round(avg_turnaround, 2),
        "throughput": round(throughput, 2),
        "context_switches": context_switches,
        "total_time": time,
        "timeline": timeline
    }
