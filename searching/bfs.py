target = "D"
graph = {"A":["B","C"], "B":["D"], "C":[], "D":[]}

from collections import deque
q = deque(["A"])
seen = set()

while q:
    node = q.popleft()
    if node == target:
        print("Found:", node)
        break
    for n in graph[node]:
        if n not in seen:
            seen.add(n)
            q.append(n)

