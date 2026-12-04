# %%
from collections import deque
from pathlib import Path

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
    content_list: list[str] = content.split("\n")
    content_list = content_list[:-1]
    return content_list


input = get_content(use_demo=False)
size_input = len(input), len(input[0])
print(f"{size_input=}\n{input}")
# On récupère toutes les coordonées des arbres avec une queue


# Pour chaque coordonnée de la queue
#   * On définit une liste de visited à nulle
#   * On regarde chaque autre élement de la queue
#       - Si l'élement est pas sur la même coor X ou Y on le mets dans visited
#       - Sinon on l'ajoute à une liste de potentiels
#       - Si j'en ai un valide je continue sur cette voie
#       - Je regarde aux 2 autres coordonées
#       - Si c'est bon j'ajoute à une liste de valide pour cet element
#   * Une fois tous les sommets traités pour la première coordonée de la queue je passe au suivant
#
# %%
def get_all_vertices():
    queue = deque()
    for i in range(len(input[0])):
        for j in range(len(input[1])):
            if input[i][j] == "#":
                queue.append((i, j))
    return queue


# %%
def check_valid_square(x1, y1, x2, y2):
    if x1 == x2:
        diff = abs(y1 - y2)
        return (x1 + diff, y1), (x1 + diff, y2)  # (x1 - diff, y1), #(x1 - diff, y2),

    if y1 == y2:
        diff = abs(x1 - x2)
        return (x1, y1 + diff), (x2, y1 + diff)  # (x1, y1 - diff),(x2, y1 - diff),
    return (), ()


test1 = check_valid_square(4, 0, 4, 4)
assert check_valid_square(4, 0, 4, 4) == ((8, 0), (8, 4)), f"{test1=}"


def is_coor_valid(coor, size_input):
    if coor:
        return bool(
            coor[0] >= 0
            and coor[0] < size_input[0]
            and coor[1] >= 0
            and coor[1] < size_input[1]
        )
    return False


assert is_coor_valid((-1, 2), (2, 2)) == False
assert is_coor_valid((1, 1), (2, 2)) == True


def is_a_tree(input, coor):
    if coor:
        x = coor[0]
        y = coor[1]
        return bool(input[x][y] == "#")
    return False


assert is_a_tree(["#..."], (0, 0)) == True
assert is_a_tree(["#..."], ()) == False


# %%
def one_vertice(queue: deque, input: list, all_visited: set):
    valid_square = 0
    visited = set()
    first_queue = queue.copy()
    x_base, y_base = queue.popleft()
    visited.add((x_base, y_base))
    while first_queue:
        # print(f"{queue=}")
        x, y = first_queue.popleft()
        if (x, y) not in visited:
            visited.add((x, y))
            candidates_1, candidates_2 = check_valid_square(x, y, x_base, y_base)
            # print(f"{candidates_1=} {candidates_2=}")
            if (
                is_coor_valid(candidates_1, size_input)
                and is_coor_valid(candidates_2, size_input)
                and is_a_tree(input, candidates_1)
                and is_a_tree(input, candidates_2)
            ):
                valid_square += 1
                # print(f"{valid_square=}")
            visited.add(candidates_1)
            visited.add(candidates_2)

    return valid_square


queue = get_all_vertices()
one_vertice(queue.copy(), input, all_visited)

# %%

all_visited = set()
total_squares = 0
queue = get_all_vertices()
print(f"{queue=}")

while len(queue) > 1:
    total_squares += one_vertice(queue.copy(), input, all_visited)
    queue.popleft()

print(f"Number square found={total_squares=}")

# %%
