traffic_list = [850, 900, 950, 950, 300, 300, 300, 300, 300, 300, 300]
servers = 10
capacity = 100
limit = 0.80
delay = 3
minimum = 10       # NEW: never go below this
quiet = 0          # NEW: quiet minutes in a row

pending = 0
ready_at = 0

for minute, traffic in enumerate(traffic_list):
    if pending > 0 and minute >= ready_at:
        servers = servers + pending
        pending = 0

    usage = traffic / (servers * capacity)
    print("Minute", minute, "| Users", traffic, "| Servers", servers, "| Usage", round(usage * 100), "%")

    if usage > limit and pending == 0:
        pending = 2
        ready_at = minute + delay
        print("   Ordered 2 servers, ready at minute", ready_at)

    # NEW: count quiet minutes
    if usage < 0.35:
        quiet = quiet + 1
    else:
        quiet = 0

    # NEW: remove 1 server after 3 quiet minutes
    if quiet >= 3 and servers > minimum:
        servers = servers - 1
        quiet = 0
        print("   Removed 1 server. Now:", servers)