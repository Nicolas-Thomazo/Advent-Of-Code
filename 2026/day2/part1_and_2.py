# %%
from pathlib import Path

######################
#### Initialise ######
######################


def get_content(use_demo: bool) -> str:
    print("*" * 50, "Import Data", "*" * 50)
    if use_demo:
        file = Path("input_example.txt")
    else:
        file = Path("input.txt")

    with open(file) as f:
        content: str = f.read()
    return content.split("\n")[0]


SEQUENCE = "roygbv"
dict_val = {}
for i, x in enumerate(SEQUENCE):
    dict_val[x] = i + 1
input = get_content(use_demo=False)
print("input=", input)
print(dict_val)
# %%

# Solution 1
size_chemin = 0
prev = 1
l = []
for x in input:
    distance = dict_val[x] - prev
    if distance <= 0:
        distance += 6
    size_chemin += distance
    prev = dict_val[x]
    l.append(distance)
print(f"Solution part 1 {size_chemin}")
# %%
# Solution 2
print(input)
count_colors = {}
for color in input:
    current_count = count_colors.get(color, 0) + 1
    count_colors.update({color: current_count})
# %%
total = 0
prev = "r"
for x in "rvbgyo":
    if x in count_colors:
        first_trajet = (dict_val[x] - dict_val[prev]) % 6
        first_trajet = first_trajet or 6
        total = total + first_trajet + (count_colors[x] - 1) * 6
        prev = x
print(f"Solution part 2 {total=}")
# %%
