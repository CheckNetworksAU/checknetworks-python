from typing import Literal

GetSingleSiteSiteRestriction = Literal['array']

GET_SINGLE_SITE_SITE_RESTRICTION_VALUES: set[GetSingleSiteSiteRestriction] = { 'array',  }

def check_get_single_site_site_restriction(value: str) -> GetSingleSiteSiteRestriction:
    if value in GET_SINGLE_SITE_SITE_RESTRICTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_SINGLE_SITE_SITE_RESTRICTION_VALUES!r}")
