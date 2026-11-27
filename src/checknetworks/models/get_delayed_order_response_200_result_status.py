from typing import Literal

GetDelayedOrderResponse200ResultStatus = Literal['Delayed']

GET_DELAYED_ORDER_RESPONSE_200_RESULT_STATUS_VALUES: set[GetDelayedOrderResponse200ResultStatus] = { 'Delayed',  }

def check_get_delayed_order_response_200_result_status(value: str) -> GetDelayedOrderResponse200ResultStatus:
    if value in GET_DELAYED_ORDER_RESPONSE_200_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DELAYED_ORDER_RESPONSE_200_RESULT_STATUS_VALUES!r}")
