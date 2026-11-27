from typing import Literal

NumberRoutingStepFallbackDisconnectResponseType2Type1 = Literal['busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404']

NUMBER_ROUTING_STEP_FALLBACK_DISCONNECT_RESPONSE_TYPE_2_TYPE_1_VALUES: set[NumberRoutingStepFallbackDisconnectResponseType2Type1] = { 'busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404',  }

def check_number_routing_step_fallback_disconnect_response_type_2_type_1(value: str) -> NumberRoutingStepFallbackDisconnectResponseType2Type1:
    if value in NUMBER_ROUTING_STEP_FALLBACK_DISCONNECT_RESPONSE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_FALLBACK_DISCONNECT_RESPONSE_TYPE_2_TYPE_1_VALUES!r}")
