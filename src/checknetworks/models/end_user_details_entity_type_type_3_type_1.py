from typing import Literal

EndUserDetailsEntityTypeType3Type1 = Literal['company', 'government', 'other', 'partnership', 'sole_trader', 'trust']

END_USER_DETAILS_ENTITY_TYPE_TYPE_3_TYPE_1_VALUES: set[EndUserDetailsEntityTypeType3Type1] = { 'company', 'government', 'other', 'partnership', 'sole_trader', 'trust',  }

def check_end_user_details_entity_type_type_3_type_1(value: str) -> EndUserDetailsEntityTypeType3Type1:
    if value in END_USER_DETAILS_ENTITY_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_ENTITY_TYPE_TYPE_3_TYPE_1_VALUES!r}")
