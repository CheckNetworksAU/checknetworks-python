from typing import Literal

DataOrderCreateEndUserTypeType1 = Literal['Business', 'Residential']

DATA_ORDER_CREATE_END_USER_TYPE_TYPE_1_VALUES: set[DataOrderCreateEndUserTypeType1] = { 'Business', 'Residential',  }

def check_data_order_create_end_user_type_type_1(value: str) -> DataOrderCreateEndUserTypeType1:
    if value in DATA_ORDER_CREATE_END_USER_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_CREATE_END_USER_TYPE_TYPE_1_VALUES!r}")
