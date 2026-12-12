from collections import deque

# (call id, caller, minutes needed)
calls = deque([("C1", "Asha", 4), ("C2", "Ravi", 2),
               ("C3", "Meera", 6), ("C4", "Kabir", 3)])
agents = {"Agent-1": 0, "Agent-2": 0}     # minute each becomes free

log = []
while calls:
    agent = min(agents, key=agents.get)        # earliest free agent
    call_id, caller, minutes = calls.popleft()     # FIFO
    start = agents[agent]
    agents[agent] = start + minutes
    log.append((call_id, caller, agent, start, start + minutes))

for call_id, caller, agent, start, end in log:
    print(f"{call_id} {caller:6} {agent}  {start:>2} -> {end:>2} min")
print("all calls finished at minute", max(agents.values()))
