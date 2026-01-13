"""
Input Format:

disk_data = {
    "initial_head": 50,
    "requests": [82, 170, 43, 140, 24, 16, 190],
    "direction": "right",      
    "disk_size": 200,
    "algo_id": "disk3"
}

"""

def scan_disk(disk_data):

    requests = sorted(disk_data["requests"])
    head = disk_data["initial_head"]
    direction = disk_data["direction"]
    disk_size = disk_data["disk_size"]

    track_sequence = [head]
    total_head_movement = 0
    direction_changes = 0
    prev_direction = direction

    left = [r for r in requests if r < head]
    right = [r for r in requests if r > head]
    left.sort(reverse=True)
    right.sort()

    if direction == "left":
        order = left + [0] + right
    else:
        order = right + [disk_size - 1] + left

    for target in order:
        movement = abs(head - target)
        total_head_movement += movement
        track_sequence.append(target)

        current_direction = "right" if target > head else "left"
        if current_direction != prev_direction:
            direction_changes += 1
        prev_direction = current_direction

        head = target

    avg_seek_time = total_head_movement / (len(track_sequence) - 1)
    throughput = (len(track_sequence) - 1) / total_head_movement if total_head_movement > 0 else 0

    return {
        "algorithm": "SCAN_DISK",
        "total_head_movement": total_head_movement,
        "avg_seek_time": round(avg_seek_time, 2),
        "throughput": round(throughput, 4),
        "direction_changes": direction_changes,
        "track_sequence": track_sequence
    }

