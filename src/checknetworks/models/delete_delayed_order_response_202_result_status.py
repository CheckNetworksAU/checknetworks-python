from typing import Literal

DeleteDelayedOrderResponse202ResultStatus = Literal['WithdrawalRequested']

DELETE_DELAYED_ORDER_RESPONSE_202_RESULT_STATUS_VALUES: set[DeleteDelayedOrderResponse202ResultStatus] = { 'WithdrawalRequested',  }

def check_delete_delayed_order_response_202_result_status(value: str) -> DeleteDelayedOrderResponse202ResultStatus:
    if value in DELETE_DELAYED_ORDER_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DELETE_DELAYED_ORDER_RESPONSE_202_RESULT_STATUS_VALUES!r}")
