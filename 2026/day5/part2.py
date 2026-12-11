# %%
import math
import re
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


input = get_content(use_demo=True)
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


res = resolve(Button(value=9, operation=Operation.add), 800)
print(f"{res=}")
res = resolve(Button(value=9, operation=Operation.multiply), res)
print(f"{res=}")
res = resolve(Button(value=9, operation=Operation.replace, value_to_replace=1), res)
print(f"{res=}")
res = resolve(Button(value=2, operation=Operation.divide, value_to_replace=1), res)
print(f"{res=}")
# %%
set_number = set()


class Graph:
    def __init__(
        self,
        button: Button,
        enfants: list[Button],
        depth: int,
        max_depth: int,
        previous_val: int,
        last_change: int = 0,
    ):
        self.button: Button = button
        self.enfants: list[Graph] | None = None
        self.depth: int = depth
        updated_val = resolve(button, previous_val)
        set_number.add(updated_val)
        if updated_val != previous_val:
            last_change = depth
        # print(f"{set_number}")
        if depth - last_change < 3:
            if self.depth < max_depth:
                graph_childrens: list = []
                for child in enfants:
                    graph_childrens.append(
                        Graph(
                            button=child,
                            enfants=enfants,
                            depth=self.depth + 1,
                            max_depth=max_depth,
                            previous_val=updated_val,
                            last_change=last_change,
                        )
                    )
                self.enfants = graph_childrens
        # else:
        #     print(f"Stop {last_change=} and current depth={depth}")

    def __repr__(self):
        size = 0
        if self.enfants:
            size = len(self.enfants)
        return (
            "-" * self.depth + f"{self.button!r} has {size} childrens {self.enfants!r}"
        )


liste_buttons = construct_input(input)
print(f"{liste_buttons=}")
previous = 0
for starter in liste_buttons:
    print("-" * 20, f"\nstart with {starter}")
    g1 = Graph(
        starter,
        enfants=liste_buttons,
        depth=1,
        max_depth=11,
        previous_val=0,
    )
    print(f"Added {len(set_number) - previous}")
    previous = len(set_number)
# %%
the_sum = 0
for x in set_number:
    the_sum += x
print(f"solution is {the_sum}")
# %%
