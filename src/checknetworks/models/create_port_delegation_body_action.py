from typing import Literal

CreatePortDelegationBodyAction = Literal['confirmAuthority', 'confirmPort']

CREATE_PORT_DELEGATION_BODY_ACTION_VALUES: set[CreatePortDelegationBodyAction] = { 'confirmAuthority', 'confirmPort',  }

def check_create_port_delegation_body_action(value: str) -> CreatePortDelegationBodyAction:
    if value in CREATE_PORT_DELEGATION_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_PORT_DELEGATION_BODY_ACTION_VALUES!r}")
