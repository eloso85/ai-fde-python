def check_agent_capacity(active_tasks):
    if active_tasks < 3:
        return "Available"
    elif active_tasks <= 6:
        return "Busy"
    else:
        return "Overloaded" 

print(check_agent_capacity(2)) 
print(check_agent_capacity(5)) 
print(check_agent_capacity(9)) 
