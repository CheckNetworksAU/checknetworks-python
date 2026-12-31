from typing import Literal

EndUserEntityTypeType1 = Literal['company', 'government', 'other', 'partnership', 'sole_trader', 'trust']

END_USER_ENTITY_TYPE_TYPE_1_VALUES: set[EndUserEntityTypeType1] = { 'company', 'government', 'other', 'partnership', 'sole_trader', 'trust',  }

def check_end_user_entity_type_type_1(value: str) -> EndUserEntityTypeType1:
    if value in END_USER_ENTITY_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_ENTITY_TYPE_TYPE_1_VALUES!r}")
