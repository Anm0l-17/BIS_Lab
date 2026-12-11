# Grey Wolf Optimiser: minimise f(x, y) = x^2 + y^2
import random

N, T, LO, HI = 20, 50, -10, 10
random.seed(1)

def f(p): return p[0] ** 2 + p[1] ** 2
def clamp(v): return max(LO, min(HI, v))

X = [[random.uniform(LO, HI) for _ in range(2)] for _ in range(N)]
best = min(X, key=f)[:]
for t in range(T):
    alpha, beta, delta = [p[:] for p in sorted(X, key=f)[:3]]
    a = 2 - 2 * t / T
    new = []
    for i in range(N):
        pos = []
        for d in range(2):
            pulls = []
            for leader in (alpha, beta, delta):
                A = 2 * a * random.random() - a
                C = 2 * random.random()
                D = abs(C * leader[d] - X[i][d])
                pulls.append(leader[d] - A * D)
            pos.append(clamp(sum(pulls) / 3))
        new.append(pos)
    X = new
    if f(alpha) < f(best):
        best = alpha[:]
print(f"RESULT: alpha=({best[0]:.6f}, {best[1]:.6f}) f={f(best):.3e}")
