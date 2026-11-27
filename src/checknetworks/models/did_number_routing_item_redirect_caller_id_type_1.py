from typing import Literal

DidNumberRoutingItemRedirectCallerIdType1 = Literal['diverting_number', 'original_caller']

DID_NUMBER_ROUTING_ITEM_REDIRECT_CALLER_ID_TYPE_1_VALUES: set[DidNumberRoutingItemRedirectCallerIdType1] = { 'diverting_number', 'original_caller',  }

def check_did_number_routing_item_redirect_caller_id_type_1(value: str) -> DidNumberRoutingItemRedirectCallerIdType1:
    if value in DID_NUMBER_ROUTING_ITEM_REDIRECT_CALLER_ID_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_ROUTING_ITEM_REDIRECT_CALLER_ID_TYPE_1_VALUES!r}")
