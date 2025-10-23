from typing import Optional
from typing import Any
from typing import Union

def process_anything(value: Any) -> str:
    return f"value{value}"

print(process_anything("1"))

def process_value(value: Union[int,str]) -> str:
    if isinstance(int):
        return f"Number:{value}"
    return f"Text:{value}"

print(process_value("dghshf"))

def sum_list(numbers: list[1,2,3]) -> str:
    return sum(numbers)

numbers: list[1,2,3]
result: int = sum_list(numbers)