import random

def run_day(limit, seed):
    random.seed(seed)                 # same seed = same day
    traffic = 800
    servers = 10
    pending = 0
    ready_at = 0
    quiet = 0
    overload = 0
    cost = 0

    for minute in range(15):
        traffic = traffic + random.randint(-100, 150)

        # 1. Start the ordered servers when ready
        if pending > 0 and minute >= ready_at:
            servers = servers + pending
            pending = 0

        # 2. Count cost (servers being started are also paid for)
        cost = cost + servers + pending

        # 3. Check how busy we are
        usage = traffic / (servers * 100)

        if usage > 1:
            overload = overload + 1

        # 4. Order more servers if busy
        if usage > limit and pending == 0:
            pending = 2
            ready_at = minute + 3

        # 5. Remove a server if quiet for 3 minutes
        if usage < 0.35:
            quiet = quiet + 1
        else:
            quiet = 0

        if quiet >= 3 and servers > 10:
            servers = servers - 1
            quiet = 0

    return overload, cost


for limit in [0.80, 0.70, 0.60]:
    bad_days = 0
    total_cost = 0
    for day in range(1000):           # 1,000 different days
        overload, cost = run_day(limit, day)
        total_cost = total_cost + cost
        if overload > 0:
            bad_days = bad_days + 1
    print("Limit", round(limit * 100), "% | overload days:", bad_days,
          "| average cost:", round(total_cost / 1000, 1))