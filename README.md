# Server Load Monte Carlo

**At what usage should we add servers: 80%, 70% or 60%?**

A small learning project that uses Monte Carlo simulation to compare server scaling limits.

## Assumptions (made-up data)

| Item | Value |
|---|---|
| Starting traffic | 800 users |
| Traffic change each minute | -100 to +150 users |
| One server handles | 100 users |
| Starting and minimum servers | 10 |
| Scale up | Add 2 servers when usage is above the limit |
| Server start-up time | 3 minutes |
| Scale down | Remove 1 server after 3 minutes below 35% usage |
| Length of one simulated "day" | 15 minutes |
| Number of simulated days | 1,000 |

## How to run

Python 3, no extra packages:

    python step6.py

Or open `index.html` in a browser to see the simulation.

## Files

| File | What it adds |
|---|---|
| `step1.py` | Calculate server usage |
| `step2.py` | Add a scaling rule |
| `step3.py` | Server start-up delay |
| `step4.py` | Remove servers when quiet |
| `step5.py` | Random traffic |
| `step6.py` | Monte Carlo comparison with cost |
| `index.html` | Web UI with the same logic as `step6.py` |

## Results

| Limit | Days with overload (of 1,000) | Average cost (server-minutes) |
|---|---|---|
| 80% | 351 | 198.5 |
| 70% | 216 | 213.5 |
| 60% | 212 | 222.7 |

Moving from 80% to 70% gave about 38% fewer overload days for about 8% more cost. Moving to 60% added cost with very little benefit, so 70% was the best balance of the three.

## What I learned

- Monte Carlo tries many random days to show how risky a rule is.
- Adding servers earlier helps, but only up to a point, because new servers take time to start.
- Choosing a limit is a trade-off between performance and cost.

## Limits

This is a learning model, not a production tool. It uses assumed data and does not include server failures, a maximum server limit or the business cost of overload.