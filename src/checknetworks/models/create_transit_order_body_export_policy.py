from typing import Literal

CreateTransitOrderBodyExportPolicy = Literal['default', 'full', 'partial']

CREATE_TRANSIT_ORDER_BODY_EXPORT_POLICY_VALUES: set[CreateTransitOrderBodyExportPolicy] = { 'default', 'full', 'partial',  }

def check_create_transit_order_body_export_policy(value: str) -> CreateTransitOrderBodyExportPolicy:
    if value in CREATE_TRANSIT_ORDER_BODY_EXPORT_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRANSIT_ORDER_BODY_EXPORT_POLICY_VALUES!r}")
