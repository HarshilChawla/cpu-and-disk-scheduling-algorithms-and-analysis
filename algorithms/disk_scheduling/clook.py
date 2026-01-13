"""
Input Format:

disk_data = {
    "initial_head": 50,
    "requests": [82, 170, 43, 140, 24, 16, 190],
    "direction": "right",     
    "disk_size": 200,         
    "algo_id": "disk6"
}

"""

def clook_disk(disk_data):
    
    requests = sorted(disk_data["requests"])
    head = disk_data["initial_head"]
    direction = disk_data["direction"]

    track_sequence = [head]
    total_head_movement = 0

    left = [r for r in requests if r < head]
    right = [r for r in requests if r > head]
    left.sort()
    right.sort()

    if direction == "right":
        order = right + left
        for target in right:
            movement = abs(target - head)
            total_head_movement += movement
            track_sequence.append(target)
            head = target

        if left: 
            movement = abs(head - left[0])
            total_head_movement += movement
            track_sequence.append(left[0])
            head = left[0]

            for target in left[1:]:
                movement = abs(target - head)
                total_head_movement += movement
                track_sequence.append(target)
                head = target

    else:  
        left.reverse()
        order = left + right
        for target in left:
            movement = abs(target - head)
            total_head_movement += movement
            track_sequence.append(target)
            head = target

        if right:  
            movement = abs(head - right[-1])
            total_head_movement += movement
            track_sequence.append(right[-1])
            head = right[-1]

            for target in reversed(right[:-1]):
                movement = abs(target - head)
                total_head_movement += movement
                track_sequence.append(target)
                head = target

    direction_changes = 2 if left and right else 0
    avg_seek_time = total_head_movement / (len(track_sequence) - 1)
    throughput = (len(track_sequence) - 1) / total_head_movement if total_head_movement > 0 else 0

    return {
        "algorithm": "C_LOOK_DISK",
        "total_head_movement": total_head_movement,
        "avg_seek_time": round(avg_seek_time, 2),
        "throughput": round(throughput, 4),
        "direction_changes": direction_changes,
        "track_sequence": track_sequence
    }
