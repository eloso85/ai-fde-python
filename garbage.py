def get_agent_status(agent):
    if agent["active_tasks"] >= 5:
        return "Busy"
    else:
        return "Ready"


agent = {
    "name": "Sentinel",
    "active_tasks": 3
}

result = get_agent_status(agent)

print(result)