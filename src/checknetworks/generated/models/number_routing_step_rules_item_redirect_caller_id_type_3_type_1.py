from typing import Literal

NumberRoutingStepRulesItemRedirectCallerIdType3Type1 = Literal['diverting_number', 'original_caller']

NUMBER_ROUTING_STEP_RULES_ITEM_REDIRECT_CALLER_ID_TYPE_3_TYPE_1_VALUES: set[NumberRoutingStepRulesItemRedirectCallerIdType3Type1] = { 'diverting_number', 'original_caller',  }

def check_number_routing_step_rules_item_redirect_caller_id_type_3_type_1(value: str) -> NumberRoutingStepRulesItemRedirectCallerIdType3Type1:
    if value in NUMBER_ROUTING_STEP_RULES_ITEM_REDIRECT_CALLER_ID_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_RULES_ITEM_REDIRECT_CALLER_ID_TYPE_3_TYPE_1_VALUES!r}")
