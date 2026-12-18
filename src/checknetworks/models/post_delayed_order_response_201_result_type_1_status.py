from typing import Literal

PostDelayedOrderResponse201ResultType1Status = Literal['AwaitingProvisioningRequest', 'Submitted']

POST_DELAYED_ORDER_RESPONSE_201_RESULT_TYPE_1_STATUS_VALUES: set[PostDelayedOrderResponse201ResultType1Status] = { 'AwaitingProvisioningRequest', 'Submitted',  }

def check_post_delayed_order_response_201_result_type_1_status(value: str) -> PostDelayedOrderResponse201ResultType1Status:
    if value in POST_DELAYED_ORDER_RESPONSE_201_RESULT_TYPE_1_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DELAYED_ORDER_RESPONSE_201_RESULT_TYPE_1_STATUS_VALUES!r}")
