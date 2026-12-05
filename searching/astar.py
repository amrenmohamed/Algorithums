target = "G"  
# Node-ka aan raadinayno waa G

graph = {"A":["B","C"],"B":["D"],"C":["E","F"],"D":["G"],"E":[], "F":[], "G":[]}  
# Graph-ka: nodes iyo deriskooda

h = {"A":5,"B":3,"C":4,"D":2,"E":7,"F":6,"G":0}  
# Heuristic values: qiimaha lagu qiyaasayo masaafada target-ka

g = {"A":0}  
# Cost-ka laga bilaabo start node A ilaa node-ka hadda la joogo

import heapq  
# Library-ga heapq: priority queue

pq = [(h["A"], "A")]  
# Priority queue: bilowga waxaa ku jira node A oo leh f = h(A) = 5

while pq:  
    # Inta pq aanu madhnayn
    f, node = heapq.heappop(pq)  
    # Ka saar node-ka leh f ugu yar (f = g + h)

    if node == target:  
        # Haddii node-kan uu yahay target
        print("Found:", node)  
        # Daabac "Found" iyo node-ka
        break  
        # Jooji loop-ka

    for n in graph[node]:  
        # Eeg deriska node-kan
        g[n] = g.get(node, 0) + 1  
        # Xisaabi cost-ka g(n) = g(current) + 1 (hal talaabo)
        
        heapq.heappush(pq, (g[n] + h[n], n))  
        # Ku dar deriska pq iyadoo f = g + h
