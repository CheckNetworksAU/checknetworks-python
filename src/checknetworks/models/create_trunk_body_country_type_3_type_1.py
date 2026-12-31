from typing import Literal

CreateTrunkBodyCountryType3Type1 = Literal['AU', 'NZ']

CREATE_TRUNK_BODY_COUNTRY_TYPE_3_TYPE_1_VALUES: set[CreateTrunkBodyCountryType3Type1] = { 'AU', 'NZ',  }

def check_create_trunk_body_country_type_3_type_1(value: str) -> CreateTrunkBodyCountryType3Type1:
    if value in CREATE_TRUNK_BODY_COUNTRY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRUNK_BODY_COUNTRY_TYPE_3_TYPE_1_VALUES!r}")
