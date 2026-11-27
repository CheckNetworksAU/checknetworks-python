from typing import Literal

GetOrderFeasibilityInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User']

GET_ORDER_FEASIBILITY_INSTALLATION_WORKFORCE_VALUES: set[GetOrderFeasibilityInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User',  }

def check_get_order_feasibility_installation_workforce(value: str) -> GetOrderFeasibilityInstallationWorkforce:
    if value in GET_ORDER_FEASIBILITY_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ORDER_FEASIBILITY_INSTALLATION_WORKFORCE_VALUES!r}")
