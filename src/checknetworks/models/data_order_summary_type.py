from typing import Literal

DataOrderSummaryType = Literal['Connect', 'Disconnect', 'Modify']

DATA_ORDER_SUMMARY_TYPE_VALUES: set[DataOrderSummaryType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_data_order_summary_type(value: str) -> DataOrderSummaryType:
    if value in DATA_ORDER_SUMMARY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_SUMMARY_TYPE_VALUES!r}")
