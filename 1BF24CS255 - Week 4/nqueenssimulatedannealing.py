import math
import random

init = [0, 1, 3, 2]
state = init.copy()


def h_cost(st, a, b):
    curr = st.copy()
    curr[a], curr[b] = curr[b], curr[a]
    cost = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if abs(curr[i] - curr[j]) == abs((i) - (j)):
                cost += 1
    return cost


def current_cost(st):
    cost = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if abs(st[i] - st[j]) == abs((i) - (j)):
                cost += 1
    return cost


T = 10.0
cooling_rate = 0.9
curr_h = current_cost(state)

while curr_h != 0 and T > 0.01:
    swap = [
        ((0, 1), h_cost(state, 0, 1)),
        ((0, 2), h_cost(state, 0, 2)),
        ((0, 3), h_cost(state, 0, 3)),
        ((1, 2), h_cost(state, 1, 2)),
        ((1, 3), h_cost(state, 1, 3)),
        ((2, 3), h_cost(state, 2, 3)),
    ]

    # Pick a random neighbor swap instead of always picking the lowest (lows)
    switch, next_h = random.choice(swap)
    delta = next_h - curr_h

    # Accept if better, or probabilistically if worse
    if delta < 0 or random.random() < math.exp(-delta / T):
        state[switch[0]], state[switch[1]] = state[switch[1]], state[switch[0]]
        curr_h = next_h
        print("Swapped:", switch, "New State:", state, "Cost:", curr_h, "T:", round(T, 3))

    T *= cooling_rate

print("Final Solution:", state)
