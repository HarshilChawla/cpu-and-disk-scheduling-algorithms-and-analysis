"""
Input Format:

disk_data = {
    "initial_head": 50,
    "requests": [82, 170, 43, 140, 24, 16, 190],
    "direction": None,
    "disk_size": 200,
    "algo_id": "disk2"
}

"""

def sstf_disk(disk_data):
    requests = disk_data["requests"].copy()
    head = disk_data["initial_head"]

    track_sequence = [head]
    total_head_movement = 0
    direction_changes = 0
    prev_direction = None

    while requests:
        closest = min(requests, key=lambda r: abs(r - head))
        movement = abs(closest - head)
        total_head_movement += movement

        direction = "right" if closest > head else "left"
        if prev_direction and direction != prev_direction:
            direction_changes += 1
        prev_direction = direction

        head = closest
        track_sequence.append(head)
        requests.remove(closest)

    avg_seek_time = total_head_movement / (len(track_sequence) - 1)
    throughput = (len(track_sequence) - 1) / total_head_movement if total_head_movement > 0 else 0

    return {
        "algorithm": "SSTF_DISK",
        "total_head_movement": total_head_movement,
        "avg_seek_time": round(avg_seek_time, 2),
        "throughput": round(throughput, 4),
        "direction_changes": direction_changes,
        "track_sequence": track_sequence
    }


