from typing import Literal

DataOrderNtdTypeType1 = Literal['1_PORT', '4_PORT']

DATA_ORDER_NTD_TYPE_TYPE_1_VALUES: set[DataOrderNtdTypeType1] = { '1_PORT', '4_PORT',  }

def check_data_order_ntd_type_type_1(value: str) -> DataOrderNtdTypeType1:
    if value in DATA_ORDER_NTD_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_NTD_TYPE_TYPE_1_VALUES!r}")
