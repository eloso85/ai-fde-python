def classify_response_time(milliseconds):
    if milliseconds < 100:
        return "Fast"
    elif milliseconds < 500:
        return "Normal"
    else:
        return "Slow"

result = classify_response_time(250)

print(result)

def count_completed_tasks(tasks):
    completed = 0

    for task in tasks:
        if task == "completed":
            completed += 1

    return completed


task_statuses = ["completed", "pending", "completed"]

result = count_completed_tasks(task_statuses)

print(result)