from typing import Literal

NumberRoutingStepTimezone = Literal['Australia/Adelaide', 'Australia/Brisbane', 'Australia/Darwin', 'Australia/Hobart', 'Australia/Melbourne', 'Australia/Perth', 'Australia/Sydney', 'Pacific/Auckland']

NUMBER_ROUTING_STEP_TIMEZONE_VALUES: set[NumberRoutingStepTimezone] = { 'Australia/Adelaide', 'Australia/Brisbane', 'Australia/Darwin', 'Australia/Hobart', 'Australia/Melbourne', 'Australia/Perth', 'Australia/Sydney', 'Pacific/Auckland',  }

def check_number_routing_step_timezone(value: str) -> NumberRoutingStepTimezone:
    if value in NUMBER_ROUTING_STEP_TIMEZONE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_TIMEZONE_VALUES!r}")
