from typing import Literal

OrderNumberBodyBlockSize = Literal[1, 10, 100]

ORDER_NUMBER_BODY_BLOCK_SIZE_VALUES: set[OrderNumberBodyBlockSize] = { 1, 10, 100,  }

def check_order_number_body_block_size(value: int) -> OrderNumberBodyBlockSize:
    if value in ORDER_NUMBER_BODY_BLOCK_SIZE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_NUMBER_BODY_BLOCK_SIZE_VALUES!r}")
