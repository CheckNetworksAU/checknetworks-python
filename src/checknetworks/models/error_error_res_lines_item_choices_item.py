from typing import Literal

ErrorErrorResLinesItemChoicesItem = Literal['allocate_number', 'cancel', 'move_number', 'suspend']

ERROR_ERROR_RES_LINES_ITEM_CHOICES_ITEM_VALUES: set[ErrorErrorResLinesItemChoicesItem] = { 'allocate_number', 'cancel', 'move_number', 'suspend',  }

def check_error_error_res_lines_item_choices_item(value: str) -> ErrorErrorResLinesItemChoicesItem:
    if value in ERROR_ERROR_RES_LINES_ITEM_CHOICES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_ERROR_RES_LINES_ITEM_CHOICES_ITEM_VALUES!r}")
