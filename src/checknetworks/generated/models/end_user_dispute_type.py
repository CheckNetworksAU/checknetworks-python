from typing import Literal

EndUserDisputeType = Literal['invoice_dispute']

END_USER_DISPUTE_TYPE_VALUES: set[EndUserDisputeType] = { 'invoice_dispute',  }

def check_end_user_dispute_type(value: str) -> EndUserDisputeType:
    if value in END_USER_DISPUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DISPUTE_TYPE_VALUES!r}")
