from typing import Literal

EndUserDetailsEntityTypeType1 = Literal['company', 'government', 'other', 'partnership', 'sole_trader', 'trust']

END_USER_DETAILS_ENTITY_TYPE_TYPE_1_VALUES: set[EndUserDetailsEntityTypeType1] = { 'company', 'government', 'other', 'partnership', 'sole_trader', 'trust',  }

def check_end_user_details_entity_type_type_1(value: str) -> EndUserDetailsEntityTypeType1:
    if value in END_USER_DETAILS_ENTITY_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_ENTITY_TYPE_TYPE_1_VALUES!r}")
