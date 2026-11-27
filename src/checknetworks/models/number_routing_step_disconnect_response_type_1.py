from typing import Literal

NumberRoutingStepDisconnectResponseType1 = Literal['busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404']

NUMBER_ROUTING_STEP_DISCONNECT_RESPONSE_TYPE_1_VALUES: set[NumberRoutingStepDisconnectResponseType1] = { 'busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404',  }

def check_number_routing_step_disconnect_response_type_1(value: str) -> NumberRoutingStepDisconnectResponseType1:
    if value in NUMBER_ROUTING_STEP_DISCONNECT_RESPONSE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_DISCONNECT_RESPONSE_TYPE_1_VALUES!r}")
