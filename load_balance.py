tasks = [4,2,7,5,3,6,8]

nodes = [0,0,0]

for i, tasks in enumerate(tasks):
    nodes[i % 3] += tasks

print("Load Balancing: " ,nodes)