def frog_jump(n):
    if n <= 1:
        return 1
    return frog_jump(n - 1) + frog_jump(n - 2)

steps = 5
ways = frog_jump(steps)
print(ways)