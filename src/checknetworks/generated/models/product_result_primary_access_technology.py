from typing import Literal

ProductResultPrimaryAccessTechnology = Literal['Enterprise Ethernet', 'Fibre', 'Fibre To The Building', 'Fibre To The Curb', 'Fibre To The Node', 'Fixed Wireless', 'HFC', 'Satellite']

PRODUCT_RESULT_PRIMARY_ACCESS_TECHNOLOGY_VALUES: set[ProductResultPrimaryAccessTechnology] = { 'Enterprise Ethernet', 'Fibre', 'Fibre To The Building', 'Fibre To The Curb', 'Fibre To The Node', 'Fixed Wireless', 'HFC', 'Satellite',  }

def check_product_result_primary_access_technology(value: str) -> ProductResultPrimaryAccessTechnology:
    if value in PRODUCT_RESULT_PRIMARY_ACCESS_TECHNOLOGY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_RESULT_PRIMARY_ACCESS_TECHNOLOGY_VALUES!r}")
