from typing import Literal

NumberRoutingStepRedirectCallerIdType2Type1 = Literal['diverting_number', 'original_caller']

NUMBER_ROUTING_STEP_REDIRECT_CALLER_ID_TYPE_2_TYPE_1_VALUES: set[NumberRoutingStepRedirectCallerIdType2Type1] = { 'diverting_number', 'original_caller',  }

def check_number_routing_step_redirect_caller_id_type_2_type_1(value: str) -> NumberRoutingStepRedirectCallerIdType2Type1:
    if value in NUMBER_ROUTING_STEP_REDIRECT_CALLER_ID_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_REDIRECT_CALLER_ID_TYPE_2_TYPE_1_VALUES!r}")
