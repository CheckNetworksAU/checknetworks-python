from typing import Literal

GetInProgressProductsTechType = Literal['EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS']

GET_IN_PROGRESS_PRODUCTS_TECH_TYPE_VALUES: set[GetInProgressProductsTechType] = { 'EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS',  }

def check_get_in_progress_products_tech_type(value: str) -> GetInProgressProductsTechType:
    if value in GET_IN_PROGRESS_PRODUCTS_TECH_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_IN_PROGRESS_PRODUCTS_TECH_TYPE_VALUES!r}")
