from typing import Literal

GetActiveProductsTechType = Literal['EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS']

GET_ACTIVE_PRODUCTS_TECH_TYPE_VALUES: set[GetActiveProductsTechType] = { 'EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS',  }

def check_get_active_products_tech_type(value: str) -> GetActiveProductsTechType:
    if value in GET_ACTIVE_PRODUCTS_TECH_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACTIVE_PRODUCTS_TECH_TYPE_VALUES!r}")
