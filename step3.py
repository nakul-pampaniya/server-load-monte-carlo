traffic_list = [850, 900, 1100, 950, 950]   # users in each minute
servers = 10
capacity = 100
limit = 0.80
delay =1          # minutes a new server takes to start

pending = 0        # servers ordered but not ready
ready_at = 0       # minute when they will be ready

for minute, traffic in enumerate(traffic_list):
    # 1. Have the ordered servers started?
    if pending > 0 and minute >= ready_at:
        servers = servers + pending
        pending = 0

    # 2. How busy are we now?
    usage = traffic / (servers * capacity)
    print("Minute", minute, "| Users", traffic, "| Servers", servers, "| Usage", round(usage * 100), "%")

    # 3. Do we need to order more?
    if usage > limit and pending == 0:
        pending = 2
        ready_at = minute + delay
        print("   Ordered 2 servers, ready at minute", ready_at)