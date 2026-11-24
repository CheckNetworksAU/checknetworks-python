from typing import Literal

EndUserDisputeStatus = Literal['open', 'rejected', 'resolved_credited', 'resolved_no_change', 'under_review']

END_USER_DISPUTE_STATUS_VALUES: set[EndUserDisputeStatus] = { 'open', 'rejected', 'resolved_credited', 'resolved_no_change', 'under_review',  }

def check_end_user_dispute_status(value: str) -> EndUserDisputeStatus:
    if value in END_USER_DISPUTE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DISPUTE_STATUS_VALUES!r}")
