# %%
import math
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
    content_list: list[str] = content.split("\n")
    content_list = content_list[:-1]
    return content_list


input = get_content(use_demo=True)
size_input = len(input), len(input[0])
print(f"{size_input=}\n{input}")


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


set_number = set()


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
        new_val = f"{previous_val}".replace(str(button.value_to_replace), str(button.value))
    return int(new_val)


res = resolve(Button(value=9, operation=Operation.add), 0)
res = resolve(Button(value=2, operation=Operation.divide), res)
res = resolve(Button(value=2, operation=Operation.divide), res)
assert res == 2
res = resolve(Button(value=9, operation=Operation.add), 0)
res = resolve(Button(value=0, operation=Operation.octal), res)
res = resolve(Button(value=0, operation=Operation.bksp), res)
assert res == 1
res = resolve(Button(value=9, operation=Operation.add), 0)
res = resolve(Button(value=0, operation=Operation.octal), res)
res = resolve(Button(value=0, operation=Operation.octal), res)
assert res == 13
res = resolve(Button(value=9, operation=Operation.add), 0)
res = resolve(Button(value=9, operation=Operation.multiply), res)
res = resolve(Button(value=9, operation=Operation.replace,value_to_replace=1), res)
assert res == 89
# %%


class Graph:
    def __init__(
        self,
        button: Button,
        enfants: list[Button],
        depth: int,
        max_depth: int,
        previous_val: int,
    ):
        self.button: Button = button
        self.enfants: list[Graph] | None = None
        self.depth: int = depth
        updated_val = resolve(button, previous_val)
        set_number.add(updated_val)
        print(f"{set_number}")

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
                    )
                )
            self.enfants = graph_childrens
        else:
            print("Stop going donw")

    def __repr__(self):
        size = 0
        if self.enfants:
            size = len(self.enfants)
        return (
            "-" * self.depth + f"{self.button!r} has {size} childrens {self.enfants!r}"
        )


list_buttons = [
    Button(value=9, operation=Operation.add),
    Button(value=9, operation=Operation.multiply),
    Button(value=2, operation=Operation.divide),
    # Button(value=2, operation=Operation.divide),
    Button(value=0, operation=Operation.octal),
    Button(value=0, operation=Operation.bksp),
]

g1 = Graph(list_buttons[0], enfants=list_buttons, depth=1, max_depth=3, previous_val=0)

the_sum = 0
for x in set_number:
    the_sum += x
print(f"solution is {the_sum}")
# %%
max_depth = 3
depth = 0
all_possibles_paths = []
# while max_depth>depth:
#     for enfant in g1.enfants:

#     all_possibles_paths.append()


# %%


# %%
