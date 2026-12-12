def hanoi(n, source, target, spare, moves):
    if n == 0:
        return
    hanoi(n - 1, source, spare, target, moves)
    moves.append(f"disc {n}: {source} -> {target}")
    hanoi(n - 1, spare, target, source, moves)

moves = []
hanoi(3, "A", "C", "B", moves)
for step, move in enumerate(moves, start=1):
    print(f"{step}. {move}")

for n in (5, 10, 20):
    m = []
    hanoi(n, "A", "C", "B", m)
    print(f"{n} discs: {len(m)} moves (2^n - 1 = {2**n - 1})")
