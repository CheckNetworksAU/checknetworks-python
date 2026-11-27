from typing import Literal

Layer2DestinationPortState = Literal['down', 'up', 'waiting_for_link']

LAYER_2_DESTINATION_PORT_STATE_VALUES: set[Layer2DestinationPortState] = { 'down', 'up', 'waiting_for_link',  }

def check_layer_2_destination_port_state(value: str) -> Layer2DestinationPortState:
    if value in LAYER_2_DESTINATION_PORT_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LAYER_2_DESTINATION_PORT_STATE_VALUES!r}")
