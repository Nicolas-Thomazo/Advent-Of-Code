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


input = get_content(use_demo=False)
print(f"{input=}")
# %%
one_input = "o??v???y"
one_input = "rgbrgbrgbr"


# %%
# is_valid = False
# n_operation = 1
# current_list = [one_input[0]]
# while not is_valid and n_operation < size:
#     for i in range(size):
#         index = size % len(current_list)
#         # if one_input[i]=="?":
#         if one_input[i] != current_list[index] and one_input[i] != "?":
#             current_list.append(one_input[i])
#             print(f"not valid for {n_operation=} -> break")
#             break
#     n_operation += 1
#     print(f"operation is now {current_list}")

# %%
# On boucle pour chaque n_operation possible jsuqu'a ce qu'il ne soit plus valide
# On fait pour chacune des contraintes index_contrainte%n_operations
# Si le résultat n'a pas déjà été vu on le mets dans un set et on passe a la contrainte suivante
# Si le résultat a été vu c'est qu'il n'est pas valide on augmente n_operation


# Comment récupérer les contraintes ?


def get_constraint_dict(one_input):
    constraints = {}
    for i, caractere in enumerate(one_input):
        liste_for_char = constraints.get(caractere, [])
        # print(f"{liste_for_char=}")
        if caractere != "?":
            constraints.update({caractere: liste_for_char + [i + 1]})
    return constraints


# constraints = get_constraint_dict(one_input)
# print(f"{constraints=}")


def get_one_line_operation(constraints, one_input):
    n_operation = 1
    size = len(one_input)
    is_valid = False
    while not is_valid and n_operation < size:
        # total_constraints=0
        print("*" * 10)
        print(f"n operation={n_operation}")
        invalid = False
        dict_set = {}
        for key, liste_constraints in constraints.items():
            for index in liste_constraints:
                # if index%n_operation:
                modulo = index % n_operation
                if modulo in dict_set and dict_set[modulo] != key:
                    print("invalid")
                    invalid = True
                    break
                dict_set[modulo] = key
            if invalid:
                break

        print(f"{dict_set=}")
        if invalid:
            n_operation += 1
        else:
            print(f"find valid for {n_operation}")
            is_valid = True
    return n_operation


one_input = "v?v?b???"
# one_input="o??v???y"
constraints = get_constraint_dict(one_input)
print(f"{constraints=}")
get_one_line_operation(constraints, one_input)

# %%
total_sum = 0
for line in input:
    # print("*"*10)
    # print(f"{line=}")
    constraints = get_constraint_dict(line)
    total_sum += get_one_line_operation(constraints, line)
print(f"{total_sum=}")

# %%
