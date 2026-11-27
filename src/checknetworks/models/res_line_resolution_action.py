from typing import Literal

ResLineResolutionAction = Literal['allocate_number', 'cancel', 'move_number', 'suspend']

RES_LINE_RESOLUTION_ACTION_VALUES: set[ResLineResolutionAction] = { 'allocate_number', 'cancel', 'move_number', 'suspend',  }

def check_res_line_resolution_action(value: str) -> ResLineResolutionAction:
    if value in RES_LINE_RESOLUTION_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RES_LINE_RESOLUTION_ACTION_VALUES!r}")
