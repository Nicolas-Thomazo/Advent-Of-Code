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
    content_list = content_list[:-1]
    return content_list


input = get_content(use_demo=True)
print(input)
# %%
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
