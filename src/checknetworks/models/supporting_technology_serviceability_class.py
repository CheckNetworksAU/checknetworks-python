from typing import Literal

SupportingTechnologyServiceabilityClass = Literal['0', '1', '10', '11', '12', '13', '2', '20', '21', '22', '23', '24', '3', '30', '31', '32', '33', '34', '4', '5', '6', '7', '8', '9']

SUPPORTING_TECHNOLOGY_SERVICEABILITY_CLASS_VALUES: set[SupportingTechnologyServiceabilityClass] = { '0', '1', '10', '11', '12', '13', '2', '20', '21', '22', '23', '24', '3', '30', '31', '32', '33', '34', '4', '5', '6', '7', '8', '9',  }

def check_supporting_technology_serviceability_class(value: str) -> SupportingTechnologyServiceabilityClass:
    if value in SUPPORTING_TECHNOLOGY_SERVICEABILITY_CLASS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUPPORTING_TECHNOLOGY_SERVICEABILITY_CLASS_VALUES!r}")
