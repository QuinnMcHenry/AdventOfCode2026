import re
from collections import defaultdict, deque

def bfs(adj, start):
    queue = deque([start])
    visited = {start}
    distances = {start:0}
    
    while queue:
        curr = queue.popleft()
        for neighbor in adj.get(curr, {}):
            if neighbor not in visited:
                visited.add(neighbor)   
                distances[neighbor] = distances[curr] + 1
                queue.append(neighbor)
    return distances

adj_tree = defaultdict(set)

with open("input.txt") as f:
    for line in f:
        linestrs = list(map(int, re.split(r'[-,]', line.rstrip())))
        key = linestrs[0]
        for rest in linestrs[1:]:
            adj_tree[key].add(rest)
            adj_tree[rest].add(key)
        del linestrs

def main():
    corners = []
    distances = defaultdict(dict)
    for node in sorted(adj_tree.keys()):
        print(f"{node} : {adj_tree[node]}")

        if len(adj_tree[node]) == 2:
            corners.append(node)
        distances[node] = bfs(adj_tree, node)
    candidates = list(distances.keys())
    for i in corners:
        print(f"I'm a corner! {i} : {adj_tree[i]}")
        for j in corners:
            if j != i:
                print(f"{i}-{j} : {distances[i][j]}") # each corner distance from eachother
        for can in candidates[:]:
            if distances[can][i] != 40:
                candidates.remove(can)

    print(candidates[0])
if __name__ == "__main__":
    main()
