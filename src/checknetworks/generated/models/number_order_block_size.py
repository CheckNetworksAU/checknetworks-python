from typing import Literal

NumberOrderBlockSize = Literal[1, 10, 100]

NUMBER_ORDER_BLOCK_SIZE_VALUES: set[NumberOrderBlockSize] = { 1, 10, 100,  }

def check_number_order_block_size(value: int) -> NumberOrderBlockSize:
    if value in NUMBER_ORDER_BLOCK_SIZE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ORDER_BLOCK_SIZE_VALUES!r}")
