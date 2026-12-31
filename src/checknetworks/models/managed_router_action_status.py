from typing import Literal

ManagedRouterActionStatus = Literal['cancelled', 'done', 'failed', 'queued', 'running']

MANAGED_ROUTER_ACTION_STATUS_VALUES: set[ManagedRouterActionStatus] = { 'cancelled', 'done', 'failed', 'queued', 'running',  }

def check_managed_router_action_status(value: str) -> ManagedRouterActionStatus:
    if value in MANAGED_ROUTER_ACTION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MANAGED_ROUTER_ACTION_STATUS_VALUES!r}")
