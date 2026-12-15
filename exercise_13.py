def generate_agent_report(agent):
    if agent["active_tasks"] < 3:
        status = "Avaiable"
    elif agent["active_tasks"] <=6:
        status = "Busy"
    else:
        status = "Overloaded"

    return f"{agent["name"]} ({agent["model"]}): {status}"

agent = {
    "name": "Guardian",
    "active_tasks": 8,
    "model": "GPT-6"
}



print(generate_agent_report(agent))