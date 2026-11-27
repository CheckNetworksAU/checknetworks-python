from typing import Literal

NumberRoutingStepFallbackDisconnectResponseType3Type1 = Literal['busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404']

NUMBER_ROUTING_STEP_FALLBACK_DISCONNECT_RESPONSE_TYPE_3_TYPE_1_VALUES: set[NumberRoutingStepFallbackDisconnectResponseType3Type1] = { 'busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404',  }

def check_number_routing_step_fallback_disconnect_response_type_3_type_1(value: str) -> NumberRoutingStepFallbackDisconnectResponseType3Type1:
    if value in NUMBER_ROUTING_STEP_FALLBACK_DISCONNECT_RESPONSE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_FALLBACK_DISCONNECT_RESPONSE_TYPE_3_TYPE_1_VALUES!r}")
