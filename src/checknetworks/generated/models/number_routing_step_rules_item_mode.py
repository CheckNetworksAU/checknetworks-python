from typing import Literal

NumberRoutingStepRulesItemMode = Literal['area', 'state']

NUMBER_ROUTING_STEP_RULES_ITEM_MODE_VALUES: set[NumberRoutingStepRulesItemMode] = { 'area', 'state',  }

def check_number_routing_step_rules_item_mode(value: str) -> NumberRoutingStepRulesItemMode:
    if value in NUMBER_ROUTING_STEP_RULES_ITEM_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_RULES_ITEM_MODE_VALUES!r}")
