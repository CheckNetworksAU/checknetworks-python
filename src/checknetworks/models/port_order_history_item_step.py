from typing import Literal

PortOrderHistoryItemStep = Literal['authorityConfirmed', 'confirmed', 'live', 'lodged', 'portedAway', 'portOutApproved', 'portOutRequested', 'rejected', 'requested', 'submitted', 'verificationCodeConfirmed', 'verificationCodeSent', 'withdrawn']

PORT_ORDER_HISTORY_ITEM_STEP_VALUES: set[PortOrderHistoryItemStep] = { 'authorityConfirmed', 'confirmed', 'live', 'lodged', 'portedAway', 'portOutApproved', 'portOutRequested', 'rejected', 'requested', 'submitted', 'verificationCodeConfirmed', 'verificationCodeSent', 'withdrawn',  }

def check_port_order_history_item_step(value: str) -> PortOrderHistoryItemStep:
    if value in PORT_ORDER_HISTORY_ITEM_STEP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_ORDER_HISTORY_ITEM_STEP_VALUES!r}")
