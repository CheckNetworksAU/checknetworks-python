from typing import Literal

SupportingTechnologyPrimaryAccessTechnology = Literal['Fibre', 'Fibre To The Building', 'Fibre To The Curb', 'Fibre To The Node', 'HFC', 'Satellite', 'Wireless']

SUPPORTING_TECHNOLOGY_PRIMARY_ACCESS_TECHNOLOGY_VALUES: set[SupportingTechnologyPrimaryAccessTechnology] = { 'Fibre', 'Fibre To The Building', 'Fibre To The Curb', 'Fibre To The Node', 'HFC', 'Satellite', 'Wireless',  }

def check_supporting_technology_primary_access_technology(value: str) -> SupportingTechnologyPrimaryAccessTechnology:
    if value in SUPPORTING_TECHNOLOGY_PRIMARY_ACCESS_TECHNOLOGY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUPPORTING_TECHNOLOGY_PRIMARY_ACCESS_TECHNOLOGY_VALUES!r}")
