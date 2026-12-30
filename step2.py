traffic = 850
servers = 10
capacity = 100
limit = 0.80       # our rule: 80%

usage = traffic / (servers * capacity)
print("Usage:", round(usage * 100), "%")

if usage > limit:
    servers = servers + 2
    print("Busy! Adding 2 servers. Now:", servers)
else:
    print("All fine. Servers:", servers)

new_usage = traffic / (servers * capacity)
print("New usage:", round(new_usage * 100), "%")