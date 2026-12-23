# %%
from collections import defaultdict, deque
from pathlib import Path

import numpy as np

######################
#### Initialise ######
######################


def get_content(use_demo: bool) -> list:
    print("*" * 50, "Import Data", "*" * 50)
    if use_demo:
        file = Path("input_example.txt")
    else:
        file = Path("input.txt")

    with open(file) as f:
        content: str = f.read()
    content_list: list[str] = content.split("\n")  # [0].split(" ")
    return content_list[:-1]


input = get_content(use_demo=True)


def create_graph(input):
    graph = defaultdict(list)

    for vertice in input:
        liste_temp = vertice.split("-")
        sommet, links = int(liste_temp[0]), liste_temp[1]
        link_sommets = [int(x) for x in links.split(",")]
        graph[sommet] += link_sommets
        for x in link_sommets:
            graph[x] += [sommet]

    return graph


graph = create_graph(input)
print(graph)
# %%
corners = []
queue = deque()
number_elems = 0
for vertice in graph:
    if len(graph[vertice]) == 2:
        corners.append(vertice)
    if len(graph[vertice]) == 4:
        queue.append(vertice)
    number_elems = max(vertice, number_elems)
dim = int(np.sqrt(number_elems))
grid_size = (dim, dim)
print(f"Corners are {corners} and size of the grid is {grid_size}")
print(f"Possibilites are {queue=}")
# %%
start = queue.pop()
for x in corners:
    end = x

# %%
start = 6
end = 7

visited = set()
q = deque([start])
niveau = 0
found = False
while not found:
    print(f"q={q}")
    niveau+=1
    current = q.pop()
    voisins = graph[current]    
    for x in voisins:
        if x not in visited:
            q.append(x)
            visited.add(x)
        if x == end:
            print(f"TERMINE {niveau=}")
            found = True

# %%
