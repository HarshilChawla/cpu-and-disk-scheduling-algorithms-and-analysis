"""
Input Format:

processes = [
    {"arrival": 0, "priority": 0, "burst": 5, "quantum": 2, "algo_id": "cpu4"},
    {"arrival": 2, "priority": 0, "burst": 3, "quantum": 2, "algo_id": "cpu4"},
    {"arrival": 4, "priority": 0, "burst": 1, "quantum": 2, "algo_id": "cpu4"},
    {"arrival": 5, "priority": 0, "burst": 2, "quantum": 2, "algo_id": "cpu4"}
]

"""

def rr_cpu(processes):

    quantum = processes[0]["quantum"]
    n = len(processes)
    remaining = [p["burst"] for p in processes]
    finish_times = [0] * n
    waiting_times = [0] * n
    turnaround_times = [0] * n
    ready_queue = []
    time = 0
    completed = 0
    context_switches = 0
    prev_process = -1
    visited = [False] * n
    timeline = []

    while completed < n:
        for i in range(n):
            if processes[i]["arrival"] <= time and not visited[i]:
                ready_queue.append(i)
                visited[i] = True

        if not ready_queue:
            if not timeline or timeline[-1]["process"] != "IDLE":
                timeline.append({"process": "IDLE", "start": time, "finish": None})
            time += 1
            continue

        if timeline and timeline[-1]["process"] == "IDLE" and timeline[-1]["finish"] is None:
            timeline[-1]["finish"] = time

        current_idx = ready_queue.pop(0)
        current = processes[current_idx]

        if prev_process != -1 and prev_process != current_idx:
            context_switches += 1
            if timeline and timeline[-1]["finish"] is None:
                timeline[-1]["finish"] = time

        if prev_process != current_idx:
            timeline.append({"process": f"CPU0{current_idx + 1}", "start": time, "finish": None})

        prev_process = current_idx

        exec_time = min(quantum, remaining[current_idx])
        remaining[current_idx] -= exec_time
        time += exec_time

        for i in range(n):
            if processes[i]["arrival"] <= time and not visited[i]:
                ready_queue.append(i)
                visited[i] = True

        if remaining[current_idx] == 0:
            completed += 1
            finish_times[current_idx] = time
            turnaround_times[current_idx] = time - processes[current_idx]["arrival"]
            waiting_times[current_idx] = turnaround_times[current_idx] - processes[current_idx]["burst"]
            if timeline and timeline[-1]["finish"] is None:
                timeline[-1]["finish"] = time
        else:
            ready_queue.append(current_idx)

    avg_waiting = sum(waiting_times) / n
    avg_turnaround = sum(turnaround_times) / n
    throughput = n / time

    return {
        "algorithm": "RR_CPU",
        "avg_waiting_time": round(avg_waiting, 2),
        "avg_turnaround_time": round(avg_turnaround, 2),
        "throughput": round(throughput, 2),
        "context_switches": context_switches,
        "total_time": time,
        "timeline": timeline
    }
