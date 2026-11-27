from typing import Literal

GetOrderFeasibilityOverlapPeriod = Literal['0', '4']

GET_ORDER_FEASIBILITY_OVERLAP_PERIOD_VALUES: set[GetOrderFeasibilityOverlapPeriod] = { '0', '4',  }

def check_get_order_feasibility_overlap_period(value: str) -> GetOrderFeasibilityOverlapPeriod:
    if value in GET_ORDER_FEASIBILITY_OVERLAP_PERIOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ORDER_FEASIBILITY_OVERLAP_PERIOD_VALUES!r}")
