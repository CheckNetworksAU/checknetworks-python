from typing import Literal

InterconnectPortState = Literal['down', 'up', 'waiting_for_link']

INTERCONNECT_PORT_STATE_VALUES: set[InterconnectPortState] = { 'down', 'up', 'waiting_for_link',  }

def check_interconnect_port_state(value: str) -> InterconnectPortState:
    if value in INTERCONNECT_PORT_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INTERCONNECT_PORT_STATE_VALUES!r}")
