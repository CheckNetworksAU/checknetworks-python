from typing import Literal

UpdateTrunkBodyCountryType2Type1 = Literal['AU', 'NZ']

UPDATE_TRUNK_BODY_COUNTRY_TYPE_2_TYPE_1_VALUES: set[UpdateTrunkBodyCountryType2Type1] = { 'AU', 'NZ',  }

def check_update_trunk_body_country_type_2_type_1(value: str) -> UpdateTrunkBodyCountryType2Type1:
    if value in UPDATE_TRUNK_BODY_COUNTRY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TRUNK_BODY_COUNTRY_TYPE_2_TYPE_1_VALUES!r}")
