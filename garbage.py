def calculate_requests(agents, requests_per_agent):
    total = agents * requests_per_agent
    return total

result = calculate_requests(4, 5)

print(result)