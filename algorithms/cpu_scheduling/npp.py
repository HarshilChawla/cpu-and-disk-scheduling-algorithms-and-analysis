"""
Input Format:

processes = [
    {"arrival": 0, "priority": 0, "burst": 5, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 2, "priority": 0, "burst": 3, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 4, "priority": 0, "burst": 1, "quantum": 0, "algo_id": "cpu3"},
    {"arrival": 5, "priority": 0, "burst": 2, "quantum": 0, "algo_id": "cpu3"}
]

"""

def npp_cpu(processes):

    n = len(processes)
    time = 0
    completed = 0
    waiting_times = [0] * n
    turnaround_times = [0] * n
    context_switches = 0
    visited = [False] * n
    ready_queue = []
    timeline = []
    prev_process = None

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

        ready_queue.sort(key=lambda idx: processes[idx]["priority"])
        current_idx = ready_queue.pop(0)
        current = processes[current_idx]

        current_process_name = f"CPU0{current_idx + 1}"
        if prev_process is not None and prev_process != current_process_name:
            context_switches += 1
        prev_process = current_process_name

        start_time = max(time, current["arrival"])
        completion_time = start_time + current["burst"]

        waiting_times[current_idx] = start_time - current["arrival"]
        turnaround_times[current_idx] = completion_time - current["arrival"]

        timeline.append({
            "process": current_process_name,
            "start": start_time,
            "finish": completion_time
        })

        time = completion_time
        completed += 1

    avg_waiting = sum(waiting_times) / n
    avg_turnaround = sum(turnaround_times) / n
    throughput = n / time

    return {
        "algorithm": "PRIORITY_NON_PREEMPTIVE_CPU",
        "avg_waiting_time": round(avg_waiting, 2),
        "avg_turnaround_time": round(avg_turnaround, 2),
        "throughput": round(throughput, 2),
        "context_switches": context_switches,
        "total_time": time,
        "timeline": timeline
    }
