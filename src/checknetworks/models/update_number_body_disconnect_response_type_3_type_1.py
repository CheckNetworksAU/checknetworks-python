from typing import Literal

UpdateNumberBodyDisconnectResponseType3Type1 = Literal['busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404']

UPDATE_NUMBER_BODY_DISCONNECT_RESPONSE_TYPE_3_TYPE_1_VALUES: set[UpdateNumberBodyDisconnectResponseType3Type1] = { 'busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404',  }

def check_update_number_body_disconnect_response_type_3_type_1(value: str) -> UpdateNumberBodyDisconnectResponseType3Type1:
    if value in UPDATE_NUMBER_BODY_DISCONNECT_RESPONSE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_NUMBER_BODY_DISCONNECT_RESPONSE_TYPE_3_TYPE_1_VALUES!r}")
