def water_jug():
    visited = set()
    stack = [(0, 0)]  
    while stack:
        a, b = stack.pop()
        if (a, b) in visited:
            continue
        visited.add((a, b))
        print(f"Jug4={a}  Jug3={b}")
        if a == 2: 
            print("Goal reached!")
            return
        stack.extend([
            (4, b),       
            (a, 3),      
            (0, b),      
            (a, 0),      
            (a - min(a, 3 - b), b + min(a, 3 - b)),  
            (a + min(b, 4 - a), b - min(b, 4 - a))   
        ])

water_jug()
