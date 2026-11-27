from typing import Literal

WorkZonePrimaryAccessTechnology = Literal['Fibre', 'Fibre To The Building', 'Fibre To The Curb', 'Fibre To The Node', 'HFC', 'Satellite', 'Wireless']

WORK_ZONE_PRIMARY_ACCESS_TECHNOLOGY_VALUES: set[WorkZonePrimaryAccessTechnology] = { 'Fibre', 'Fibre To The Building', 'Fibre To The Curb', 'Fibre To The Node', 'HFC', 'Satellite', 'Wireless',  }

def check_work_zone_primary_access_technology(value: str) -> WorkZonePrimaryAccessTechnology:
    if value in WORK_ZONE_PRIMARY_ACCESS_TECHNOLOGY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WORK_ZONE_PRIMARY_ACCESS_TECHNOLOGY_VALUES!r}")
