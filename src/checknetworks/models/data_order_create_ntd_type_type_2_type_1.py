from typing import Literal

DataOrderCreateNtdTypeType2Type1 = Literal['1_PORT', '4_PORT']

DATA_ORDER_CREATE_NTD_TYPE_TYPE_2_TYPE_1_VALUES: set[DataOrderCreateNtdTypeType2Type1] = { '1_PORT', '4_PORT',  }

def check_data_order_create_ntd_type_type_2_type_1(value: str) -> DataOrderCreateNtdTypeType2Type1:
    if value in DATA_ORDER_CREATE_NTD_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_CREATE_NTD_TYPE_TYPE_2_TYPE_1_VALUES!r}")
