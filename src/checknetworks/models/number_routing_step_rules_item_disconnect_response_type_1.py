from typing import Literal

NumberRoutingStepRulesItemDisconnectResponseType1 = Literal['busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404']

NUMBER_ROUTING_STEP_RULES_ITEM_DISCONNECT_RESPONSE_TYPE_1_VALUES: set[NumberRoutingStepRulesItemDisconnectResponseType1] = { 'busy_486', 'hangup', 'no_answer', 'out_of_service_410', 'reject_603', 'unallocated_404',  }

def check_number_routing_step_rules_item_disconnect_response_type_1(value: str) -> NumberRoutingStepRulesItemDisconnectResponseType1:
    if value in NUMBER_ROUTING_STEP_RULES_ITEM_DISCONNECT_RESPONSE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_RULES_ITEM_DISCONNECT_RESPONSE_TYPE_1_VALUES!r}")
