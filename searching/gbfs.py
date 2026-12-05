target = "G"  
graph = {"A":["B","C"], "B":["D"], "C":["E","F"], "D":["G"], "E":[], "F":[], "G":[]}  
 
h = {"A":5,"B":3,"C":4,"D":2,"E":7,"F":6,"G":0}  
# Heuristic values (qiimaha lagu qiimeynayo nodes)

import heapq  
# Import library-ga heapq si aan u isticmaalno **priority queue**

pq = [(h["A"], "A")]  
# Priority queue: bilowga waxaa ku jira node A oo leh heuristic 5

while pq:  
    # Inta pq aanu madhnayn, socodka algorithm-ka wuu soconayaa
    _, node = heapq.heappop(pq)  
    # Ka saar node-ka ugu yar heuristic value (priority) ee pq
    
    if node == target:  
        # Haddii node-kan uu yahay target
        print("Found:", node)  
        # Daabac "Found" iyo node-ka
        break  
        # Jooji loop-ka

    for n in graph[node]:  
        # Eeg deriska node-kan
        heapq.heappush(pq, (h[n], n))  
        # Ku dar deriska pq iyadoo lagu saleynayo heuristic value
