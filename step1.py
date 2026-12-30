traffic = 1100   # users right now
servers = 10       # running servers
capacity = 100     # users one server can handle

total_capacity = servers * capacity
usage = traffic / total_capacity

print("Total capacity:", total_capacity)
print("Usage:", usage * 100, "%")