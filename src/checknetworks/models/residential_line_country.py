from typing import Literal

ResidentialLineCountry = Literal['AU']

RESIDENTIAL_LINE_COUNTRY_VALUES: set[ResidentialLineCountry] = { 'AU',  }

def check_residential_line_country(value: str) -> ResidentialLineCountry:
    if value in RESIDENTIAL_LINE_COUNTRY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_COUNTRY_VALUES!r}")
