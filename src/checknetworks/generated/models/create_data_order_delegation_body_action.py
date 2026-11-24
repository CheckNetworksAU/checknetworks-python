from typing import Literal

CreateDataOrderDelegationBodyAction = Literal['pickAppointment']

CREATE_DATA_ORDER_DELEGATION_BODY_ACTION_VALUES: set[CreateDataOrderDelegationBodyAction] = { 'pickAppointment',  }

def check_create_data_order_delegation_body_action(value: str) -> CreateDataOrderDelegationBodyAction:
    if value in CREATE_DATA_ORDER_DELEGATION_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_DATA_ORDER_DELEGATION_BODY_ACTION_VALUES!r}")
