from typing import Literal

EndUserSafetyRecordRepresentativesItemAuthoritiesItem = Literal['billing', 'complaints', 'dfv', 'full', 'hardship', 'scam', 'technical']

END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_AUTHORITIES_ITEM_VALUES: set[EndUserSafetyRecordRepresentativesItemAuthoritiesItem] = { 'billing', 'complaints', 'dfv', 'full', 'hardship', 'scam', 'technical',  }

def check_end_user_safety_record_representatives_item_authorities_item(value: str) -> EndUserSafetyRecordRepresentativesItemAuthoritiesItem:
    if value in END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_AUTHORITIES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_AUTHORITIES_ITEM_VALUES!r}")
