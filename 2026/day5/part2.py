# %%
import math
import re
from collections import deque
from enum import Enum, auto
from pathlib import Path

from pydantic import BaseModel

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
    content_list: list[str] = content.split("\n")[0].split(" ")
    return content_list


input = get_content(use_demo=False)
size_input = len(input)


# %%
class Operation(Enum):
    multiply = auto()
    replace = auto()
    divide = auto()
    octal = auto()
    bksp = auto()
    add = auto()

    def __repr__(self):
        return self.name


class Button(BaseModel):
    value: int
    operation: Operation
    value_to_replace: int = 0

    def __repr__(self):
        return f"[{self.value, self.operation}]"


def construct_input(input) -> list[Button]:
    liste_buttons = []
    for x in input:
        replace_if_exist = 0
        if re.search(r"\[\d\]", x):
            found = re.search(r"\d", x).group(0)  # type:ignore
            operation = Operation.add
        elif re.search(r"\[\*\d\]", x):
            found = re.search(r"\d", x).group(0)  # type:ignore
            operation = Operation.multiply
        elif re.search(r"\[bksp\]", x):
            found = 0
            operation = Operation.bksp
        elif re.search(r"\[\/\d\]", x):
            found = re.search(r"\d", x).group(0)  # type:ignore
            operation = Operation.divide
        elif re.search(r"\[oct\]", x):
            found = 0
            operation = Operation.octal
        elif re.search(r"\[\d->\d\]", x):
            match = re.search(r"(\d)->(\d)", x)
            found = match.group(2)  # type: ignore
            replace_if_exist = int(match.group(1))  # type: ignore
            operation = Operation.replace
        else:
            raise ValueError("operation should be assigned")

        liste_buttons.append(
            Button(
                value=int(found), operation=operation, value_to_replace=replace_if_exist
            )
        )
    return liste_buttons


def resolve(button, previous_val):
    operation = button.operation
    value = button.value
    if operation == Operation.multiply:
        new_val = previous_val * value
    elif operation == Operation.add:
        new_val = f"{previous_val}{value}"
    elif operation == Operation.divide:
        new_val = math.floor(previous_val / value)
    elif operation == Operation.bksp:
        new_val = str(previous_val)[:-1]
        if new_val == "":
            new_val = "0"
    elif operation == Operation.octal:
        new_val = oct(previous_val)[2:]
    elif operation == Operation.replace:
        new_val = f"{previous_val}".replace(
            str(button.value_to_replace), str(button.value)
        )
    if len(str(new_val)) > 4:
        new_val = previous_val
    return int(new_val)


liste_buttons = construct_input(input)
print(f"{liste_buttons=}")


first = liste_buttons[0]
q = deque([0])
set_number = set()
iterations = 0
while q and iterations < 1_000_000:
    pop_val = q.pop()

    for button in liste_buttons:
        new_val = resolve(button, pop_val)
        if new_val not in set_number:
            set_number.add(new_val)
            q.append(new_val)
    iterations += 1

print(f"Solution is {sum(set_number)}, stop at {iterations}")

# %%
