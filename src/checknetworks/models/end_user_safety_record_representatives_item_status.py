from typing import Literal

EndUserSafetyRecordRepresentativesItemStatus = Literal['active', 'revoked']

END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_STATUS_VALUES: set[EndUserSafetyRecordRepresentativesItemStatus] = { 'active', 'revoked',  }

def check_end_user_safety_record_representatives_item_status(value: str) -> EndUserSafetyRecordRepresentativesItemStatus:
    if value in END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_STATUS_VALUES!r}")
