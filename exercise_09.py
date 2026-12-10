agent = {
    "name": "Guardian",
    "status": "Idle",
    "tasks": 2
}

agent["status"] = "Running"
agent["tasks"] = 5
agent["model"] = "GPT-6"

print(agent["name"])
print(agent["status"])
print(agent["tasks"])
print(agent["model"])