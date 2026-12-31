from typing import Literal

PortState = Literal['activated', 'awaiting_authority', 'cancelled', 'confirmed', 'draft', 'port_out_approved', 'port_out_requested', 'ported_away', 'ppv_sent', 'ppv_validated', 'rejected', 'requested', 'scheduled', 'submitted', 'submitted_upstream']

PORT_STATE_VALUES: set[PortState] = { 'activated', 'awaiting_authority', 'cancelled', 'confirmed', 'draft', 'port_out_approved', 'port_out_requested', 'ported_away', 'ppv_sent', 'ppv_validated', 'rejected', 'requested', 'scheduled', 'submitted', 'submitted_upstream',  }

def check_port_state(value: str) -> PortState:
    if value in PORT_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_STATE_VALUES!r}")
