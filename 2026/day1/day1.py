# %%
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
    content_list: list[str] = content.split("\n")
    content_list = content_list[:-1]
    return content_list


input = get_content(use_demo=True)
print(input)

# %%
dict_val = {}
for x in input:
    x = int(x)
    dict_val.update({x: dict_val.get(x, 0) + 1})
print(dict_val)
array = np.array(list(dict_val.values()))
array
# %%
index = np.argsort(array)
top_val = np.array(list(dict_val.keys()))[index[::-1]][:3]
print("Part 1 solution=", np.prod(top_val))
# %%
##### Part 2 #####
minus_val = np.array(list(dict_val.keys()))[index][:3]
print("Part 2 solution", np.prod(minus_val))

# %%
