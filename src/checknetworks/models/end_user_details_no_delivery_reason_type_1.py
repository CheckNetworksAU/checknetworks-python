from typing import Literal

EndUserDetailsNoDeliveryReasonType1 = Literal['external', 'no_bill']

END_USER_DETAILS_NO_DELIVERY_REASON_TYPE_1_VALUES: set[EndUserDetailsNoDeliveryReasonType1] = { 'external', 'no_bill',  }

def check_end_user_details_no_delivery_reason_type_1(value: str) -> EndUserDetailsNoDeliveryReasonType1:
    if value in END_USER_DETAILS_NO_DELIVERY_REASON_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_NO_DELIVERY_REASON_TYPE_1_VALUES!r}")
