target = "D"  
graph = {"A":["B","C"], "B":["D"], "C":[], "D":[]}  
 
stack = ["A"]  
# Stack-ka waxaa lagu bilaabay node A (meesha aan ka bilaabayno DFS)

seen = set()  
# Set-ka seen wuxuu xusuusanayaa nodes hore loo booqday

while stack:  
    # Inta stack-ka aanu madhnayn, socodka DFS wuu soconayaa
    node = stack.pop()  
    # Ka saar node-ka ugu dambeeya stack (DFS waa LIFO - Last In First Out)
    
    if node == target:  
        # Haddii node-kan uu yahay target
        print("Found:", node)  
        # Daabac "Found" iyo node-ka
        break  
        # Jooji loop-ka DFS

    for n in graph[node]:  
        # Eeg deriska node-kan
        if n not in seen:  
            # Haddii deriska aan hore loo booqan
            seen.add(n)  
            # Calaamadee deriska sidii la booqday
            stack.append(n)  
            # Ku dar deriska stack-ka si DFS uu u socdo
