from typing import Literal

DataOrderNtdTypeType3Type1 = Literal['1_PORT', '4_PORT']

DATA_ORDER_NTD_TYPE_TYPE_3_TYPE_1_VALUES: set[DataOrderNtdTypeType3Type1] = { '1_PORT', '4_PORT',  }

def check_data_order_ntd_type_type_3_type_1(value: str) -> DataOrderNtdTypeType3Type1:
    if value in DATA_ORDER_NTD_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_NTD_TYPE_TYPE_3_TYPE_1_VALUES!r}")
