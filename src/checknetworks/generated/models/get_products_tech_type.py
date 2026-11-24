from typing import Literal

GetProductsTechType = Literal['EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS']

GET_PRODUCTS_TECH_TYPE_VALUES: set[GetProductsTechType] = { 'EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS',  }

def check_get_products_tech_type(value: str) -> GetProductsTechType:
    if value in GET_PRODUCTS_TECH_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_PRODUCTS_TECH_TYPE_VALUES!r}")
