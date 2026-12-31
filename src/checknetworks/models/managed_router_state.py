from typing import Literal

ManagedRouterState = Literal['not_heard_from', 'not_managed', 'online', 'waiting']

MANAGED_ROUTER_STATE_VALUES: set[ManagedRouterState] = { 'not_heard_from', 'not_managed', 'online', 'waiting',  }

def check_managed_router_state(value: str) -> ManagedRouterState:
    if value in MANAGED_ROUTER_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MANAGED_ROUTER_STATE_VALUES!r}")
