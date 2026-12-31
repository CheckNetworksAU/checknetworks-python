from typing import Literal

ManagedRouterActionAction = Literal['factory_reset', 'firmware', 'reboot', 'settings']

MANAGED_ROUTER_ACTION_ACTION_VALUES: set[ManagedRouterActionAction] = { 'factory_reset', 'firmware', 'reboot', 'settings',  }

def check_managed_router_action_action(value: str) -> ManagedRouterActionAction:
    if value in MANAGED_ROUTER_ACTION_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MANAGED_ROUTER_ACTION_ACTION_VALUES!r}")
