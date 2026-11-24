from typing import Literal

NumberRoutingStepFailoverType0Trigger = Literal['afterSeconds', 'whenUnreachable']

NUMBER_ROUTING_STEP_FAILOVER_TYPE_0_TRIGGER_VALUES: set[NumberRoutingStepFailoverType0Trigger] = { 'afterSeconds', 'whenUnreachable',  }

def check_number_routing_step_failover_type_0_trigger(value: str) -> NumberRoutingStepFailoverType0Trigger:
    if value in NUMBER_ROUTING_STEP_FAILOVER_TYPE_0_TRIGGER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_FAILOVER_TYPE_0_TRIGGER_VALUES!r}")
