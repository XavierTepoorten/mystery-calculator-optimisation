import gurobipy as gp

#Sets
N = range(1, 64)
C = [0,1,2,3,4,5]


#Data
corner = {0:1, 1:2, 2: 4, 3: 8, 4: 16, 5:32}

m = gp.Model("Mystery Calculator")

#Variables
X = {(n, c): 
    m.addVar(vtype=gp.GRB.BINARY)
    for n in N for c in C}

#Constraints
CornerValue = {n: 
    m.addConstr(gp.quicksum(X[n,c]*corner[c] for c in C) == n) 
    for n in N}

m.optimize()

for c in C:
    card_values = []
    for n in N:
        if X[n,c].x >= 1:
            card_values.append(n)
    print("Card", c, "has values", card_values)
            
    