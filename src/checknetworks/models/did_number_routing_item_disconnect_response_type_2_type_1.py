from typing import Literal

DidNumberRoutingItemDisconnectResponseType2Type1 = Literal['busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404']

DID_NUMBER_ROUTING_ITEM_DISCONNECT_RESPONSE_TYPE_2_TYPE_1_VALUES: set[DidNumberRoutingItemDisconnectResponseType2Type1] = { 'busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404',  }

def check_did_number_routing_item_disconnect_response_type_2_type_1(value: str) -> DidNumberRoutingItemDisconnectResponseType2Type1:
    if value in DID_NUMBER_ROUTING_ITEM_DISCONNECT_RESPONSE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_ROUTING_ITEM_DISCONNECT_RESPONSE_TYPE_2_TYPE_1_VALUES!r}")
