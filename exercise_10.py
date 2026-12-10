def calculate_tasks(agents, tasks_per_agents):
    total = agents * tasks_per_agents
    return total

result = calculate_tasks(3,8)

print(f"total tasks: {result}")