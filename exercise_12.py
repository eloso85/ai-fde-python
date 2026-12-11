def count_overloaded(workloads):
    count = 0

    for task in workloads:
        if task >= 7:
            count += 1
    return count

agent_workloads = [2, 8, 5, 10, 3, 7]

results = count_overloaded(agent_workloads)

print(f"Overloaded agents: {results}")