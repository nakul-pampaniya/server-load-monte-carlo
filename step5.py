import random
random.seed(1)     # remove the first # to get the same "random" day every time

# Create 15 minutes of random traffic
traffic_list = []
traffic = 800
for i in range(15):
    traffic = traffic + random.randint(-100, 150)
    traffic_list.append(traffic)

# Settings
servers = 10
capacity = 100     # users one server can handle
limit = 0.60       # order more above 80%
delay = 1          # minutes to start a server
minimum = 10       # never go below this

quiet = 0
pending = 0
ready_at = 0
overload = 0

for minute, traffic in enumerate(traffic_list):
    # 1. Start the ordered servers when ready
    if pending > 0 and minute >= ready_at:
        servers = servers + pending
        pending = 0

    # 2. Check how busy we are
    usage = traffic / (servers * capacity)
    print("Minute", minute, "| Users", traffic, "| Servers", servers, "| Usage", round(usage * 100), "%")

    if usage > 1:
        overload = overload + 1

    # 3. Order more servers if busy
    if usage > limit and pending == 0:
        pending = 2
        ready_at = minute + delay
        print("   Ordered 2 servers, ready at minute", ready_at)

    # 4. Remove a server if quiet for 3 minutes
    if usage < 0.35:
        quiet = quiet + 1
    else:
        quiet = 0

    if quiet >= 3 and servers > minimum:
        servers = servers - 1
        quiet = 0
        print("   Removed 1 server. Now:", servers)

print("Overloaded minutes:", overload)