"""
Input Format:

disk_data = {
    "initial_head": 50,
    "requests": [82, 170, 43, 140, 24, 16, 190],
    "direction": "right",     # "left" or "right"
    "disk_size": 200,
    "algo_id": "disk5"
}

"""

def cscan_disk(disk_data):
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
    left.sort()
    right.sort()

    if direction == "right":
        order = right + left
        for target in right:
            movement = abs(head - target)
            total_head_movement += movement
            track_sequence.append(target)
            head = target

        if track_sequence[-1] != disk_size - 1:
            total_head_movement += abs((disk_size - 1) - head)
            track_sequence.append(disk_size - 1)
            head = 0
            total_head_movement += disk_size - 1  
            track_sequence.append(head)

        for target in left:
            movement = abs(target - head)
            total_head_movement += movement
            track_sequence.append(target)
            head = target

    else:  
        left.reverse()
        order = left + right
        for target in left:
            movement = abs(head - target)
            total_head_movement += movement
            track_sequence.append(target)
            head = target

        if track_sequence[-1] != 0:
            total_head_movement += head
            track_sequence.append(0)
            head = disk_size - 1
            total_head_movement += disk_size - 1  
            track_sequence.append(head)

        for target in right:
            movement = abs(target - head)
            total_head_movement += movement
            track_sequence.append(target)
            head = target

    direction_changes = 2 if left and right else 0

    avg_seek_time = total_head_movement / (len(track_sequence) - 1)
    throughput = (len(track_sequence) - 1) / total_head_movement if total_head_movement > 0 else 0

    return {
        "algorithm": "C_SCAN_DISK",
        "total_head_movement": total_head_movement,
        "avg_seek_time": round(avg_seek_time, 2),
        "throughput": round(throughput, 4),
        "direction_changes": direction_changes,
        "track_sequence": track_sequence
    }
