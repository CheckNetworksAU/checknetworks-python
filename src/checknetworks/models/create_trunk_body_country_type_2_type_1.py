from typing import Literal

CreateTrunkBodyCountryType2Type1 = Literal['AU', 'NZ']

CREATE_TRUNK_BODY_COUNTRY_TYPE_2_TYPE_1_VALUES: set[CreateTrunkBodyCountryType2Type1] = { 'AU', 'NZ',  }

def check_create_trunk_body_country_type_2_type_1(value: str) -> CreateTrunkBodyCountryType2Type1:
    if value in CREATE_TRUNK_BODY_COUNTRY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRUNK_BODY_COUNTRY_TYPE_2_TYPE_1_VALUES!r}")
