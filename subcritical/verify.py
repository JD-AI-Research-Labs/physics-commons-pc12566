"""Finite integer and rational checks for jump counting on rings."""
from fractions import Fraction
from itertools import product
from random import Random


def tents():
    for value in range(4097):
        total = 0
        for j in range(14):
            h = 2 ** j
            total += max(0, min(2 * value - h, 2 * h - value))
        assert total == value
    print("dyadic partition", 4097)


def twice_A(values):
    size = len(values)
    return [2 * v - values[x-1] - values[(x+1) % size]
            for x, v in enumerate(values)]


def convolve(kernel, field):
    return [sum(c * field[(x-z) % len(field)] for z, c in kernel.items())
            for x in range(len(field))]


def signs():
    rng = Random(12566)
    tested = kernels = 0
    for size in (13, 17, 26):
        count = size // 2
        state = [int(x < count) for x in range(size)]
        initial = state[:]
        noise = [0] * size  # twice the cumulative arrival noise
        jumps = [0] * size
        for step in range(12):
            old = state[:]
            old_noise = noise[:]
            old_jumps = jumps[:]
            flow = [0] * size
            signed = [0] * size
            active = {x for x in range(size) if state[x]}
            while active:
                x = min(active)
                if state[x] == 1 and rng.randrange(3):
                    active.remove(x)
                    continue
                sign = rng.choice((-1, 1))
                y = (x + sign) % size
                state[x] -= 1
                if state[x] == 0:
                    active.remove(x)
                state[y] += 1
                active.add(y)
                jumps[x] += 1
                signed[x] += sign
                noise[y] += 1
                noise[(x-sign) % size] -= 1
                flow[x if sign == 1 else y] += sign
            local = [a-b for a, b in zip(jumps, old_jumps)]
            for x in range(size):
                assert flow[x] - flow[x-1] == old[x] - state[x]
                assert noise[x] - old_noise[x] == signed[x-1] - signed[(x+1) % size]
                for n in range(1, size):
                    y = (x+n) % size
                    flux = sum(flow[(x+i) % size] for i in range(n))
                    interior = sum(signed[(x+i) % size] for i in range(1, n))
                    assert 2*flux == local[x]-local[y]+signed[x]+signed[y]+2*interior
                    tested += 1
            for r in range(1, (size+3) // 4):
                # K and B scaled by r^2
                K = {z: r-abs(z) for z in range(-r+1, r)}
                B = {z: sum(c * abs(z-w) for w, c in K.items()) - r*r*abs(z)
                     for z in range(-r, r+1)}
                corrected = [2*r*r*v - b for v, b in zip(jumps, convolve(B, noise))]
                right = [4*r*r*(a-b)+2*k for a, b, k in
                         zip(initial, state, convolve(K, noise))]
                assert twice_A(corrected) == right
                kernels += 1
    print("signed intervals", tested)
    print("corrected balances", kernels)


def obstacle(state, p):
    # Maximize killed potentials over proper intervals containing each site.
    size = len(state)
    w = [0] * size
    for left in range(size):
        for n in range(1, size):
            values = [state[(left+j) % size] - p for j in range(n)]
            for i in range(1, n+1):
                x = (left+i-1) % size
                val = sum(2 * min(i, j) * (n+1-max(i, j)) * a
                          for j, a in enumerate(values, 1)) / (n+1)
                w[x] = max(w[x], val)
    for x, lap in enumerate(twice_A(w)):
        residual = lap - 2*state[x] + 2*p
        assert residual >= 0 and w[x]*residual == 0
    return w


def obstacles():
    tested = 0
    for size in range(3, 8):
        for state in product((0, 1), repeat=size):
            if 2*sum(state) >= size:
                continue
            first = obstacle(state, Fraction(1, 2))
            second = obstacle(state, Fraction(2, 3))
            assert all(0 <= a-b <= Fraction(size*size, 24)
                       for a, b in zip(first, second))
            tested += 1
    print("obstacle pairs", tested)


if __name__ == "__main__":
    tents()
    signs()
    obstacles()
