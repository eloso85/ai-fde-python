def count_available_agents(workloads):
    count = 0 

    for task in workloads:
        if task < 3:
            count += 1
    return count

agent_workloads = [1, 8, 2, 6, 9]

def check_system_capacity(workloads):
    agent_workloads = count_available_agents(workloads)

    if agent_workloads >= 2:
        status = "System ready"
    else:
        status = "Insufficient capacity"

    return status

print(check_system_capacity(agent_workloads))