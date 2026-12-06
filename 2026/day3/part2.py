# %%
from pathlib import Path

import matplotlib.pyplot as plt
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
    content_list: list[str] = content.split("\n")
    content_list = content_list[:-1]
    return content_list


input = get_content(use_demo=False)
size_input = len(input), len(input[0])
print(f"{size_input=}\n{input}")
# %%
# parcourir tous élements de la matrice
# A chaque case on regarde tous les autres éléments de la matrice
# Si c'est un arbre, on regarde aux 2 autres coordonées si il y a également un arbre
# Sinon on continue

# Calculer pour un valeur donné


# %%
def cartesian(x, y, x1, y1):
    return (x - x1) ** 2 + (y - y1) ** 2


def verify_square_from_2_points(x, y, i, j, input, debug=False):
    dx = i - x
    dy = j - y
    x1 = x + dy
    y1 = y - dx
    x2 = i + dy
    y2 = j - dx
    diff = cartesian(x, y, i, j)

    if x1 >= len(input) or y1 >= len(input[0]) or x1 < 0 or y1 < 0:
        return False
    if x2 >= len(input) or y2 >= len(input[0]) or x2 < 0 or y2 < 0:
        return False
    if (
        cartesian(x, y, x1, y1) != diff
        or cartesian(i, j, x2, y2) != diff
        or cartesian(x1, y1, x2, y2) != diff
    ):
        return False
    is_square = input[x1][y1] == "#" and input[x2][y2] == "#"
    if debug and is_square:
        print("x,y", x, y, "i,j", i, j)
        print("x1,y1", x1, y1, "x2,y2", x2, y2)
        array = np.zeros((5, 5))
        array[x, y] = 1
        array[i, j] = 1
        array[x1, y1] = 2
        array[x2, y2] = 3
        print(array)
        plt.imshow(array, origin="upper", interpolation="nearest")
        plt.colorbar()

        plt.xticks(np.arange(array.shape[1]) + 0.5)
        plt.yticks(np.arange(array.shape[0]) + 0.5)

        plt.grid(color="white", linewidth=1)

        plt.xlim(-0.5, array.shape[1] - 0.5)
        plt.ylim(array.shape[0] - 0.5, -0.5)
        plt.show()
    return is_square


x = 1
y = 1
i = 3
j = 3
verify_square_from_2_points(x, y, i, j, input, debug=True)


# %%
def count_square_one_point(x, y):
    compteur = 0
    for i in range(x, size_input[0]):
        for j in range(size_input[1]):
            if j <= y:
                continue
            condition_inital = x != i or y != j
            if condition_inital and input[i][j] == "#" and input[x][y] == "#":
                # print(f"{i=},{j=}")
                is_square = verify_square_from_2_points(x, y, i, j, input, debug=False)
                if is_square:
                    compteur += 1
                    #print(f"new square {x=},{y=} {i=},{j=}")
    #if compteur > 1:
        #print(f"Count for {x=},{y=} {compteur} squares")
    return compteur


# x, y = 0, 2
# count_square_one_point(x, y)

total_count = 0
for x in range(size_input[0]):
    for y in range(size_input[1]):
        total_count += count_square_one_point(x, y)
print(f"{total_count=}")

# %%
