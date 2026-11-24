from typing import Literal

NumberRoutingStepWindowsItemRedirectCallerIdType3Type1 = Literal['diverting_number', 'original_caller']

NUMBER_ROUTING_STEP_WINDOWS_ITEM_REDIRECT_CALLER_ID_TYPE_3_TYPE_1_VALUES: set[NumberRoutingStepWindowsItemRedirectCallerIdType3Type1] = { 'diverting_number', 'original_caller',  }

def check_number_routing_step_windows_item_redirect_caller_id_type_3_type_1(value: str) -> NumberRoutingStepWindowsItemRedirectCallerIdType3Type1:
    if value in NUMBER_ROUTING_STEP_WINDOWS_ITEM_REDIRECT_CALLER_ID_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_WINDOWS_ITEM_REDIRECT_CALLER_ID_TYPE_3_TYPE_1_VALUES!r}")
