from typing import Literal

ProductResultTechnology = Literal['EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS']

PRODUCT_RESULT_TECHNOLOGY_VALUES: set[ProductResultTechnology] = { 'EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS',  }

def check_product_result_technology(value: str) -> ProductResultTechnology:
    if value in PRODUCT_RESULT_TECHNOLOGY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_RESULT_TECHNOLOGY_VALUES!r}")
