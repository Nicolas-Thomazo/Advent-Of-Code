# %%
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
    content_list = [x for x in content_list if x != ""]
    return content_list


input = get_content(use_demo=True)
print(f"{input=}")
# %%
one_input = "o??v???y"
one_input="rgbrgbrgbr"
constraints = {}
for i, caractere in enumerate(one_input):
    liste_for_char = constraints.get(caractere, [])
    print(f"{liste_for_char=}")
    constraints.update({caractere: liste_for_char + [i + 1]})
print(f"{constraints=}")
# %%
size = len(one_input)
is_valid = False
n_operation = 1
current_list = [one_input[0]]
while not is_valid and n_operation < size:
    for i in range(size):
        index = size % len(current_list)
        # if one_input[i]=="?":
        if one_input[i] != current_list[index] and one_input[i] != "?":
            current_list.append(one_input[i])
            print(f"not valid for {n_operation=} -> break")
            break
    n_operation += 1
    print(f"operation is now {current_list}")

# %%
# On boucle pour chaque n_operation possible jsuqu'a ce qu'il ne soit plus valide
# On fait pour chacune des contraintes index_contrainte%n_operations
# Si le résultat n'a pas déjà été vu on le mets dans un set et on passe a la contrainte suivante
# Si le résultat a été vu c'est qu'il n'est pas valide on augmente n_operation

# Comment récupérer les contraintes ?
n_operation = 1
is_valid = False
while not is_valid and n_operation < size:
    set_dict = set()
    for key, liste_constraints in constraints.items():
        #print(f"key={key}")
        if key=="?":
            continue
        for index in liste_constraints:
            # if index%n_operation:
            set_dict.add(index % n_operation)
    print(f"at {n_operation} {set_dict=}")
    if len(set_dict)!=len(constraints)-1:
        n_operation+=1
    else:
        print(f"find valid for {n_operation}")
        is_valid=True


print(f"{n_operation=} and {set_dict=}")
# %%
