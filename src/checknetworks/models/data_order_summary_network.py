from typing import Literal

DataOrderSummaryNetwork = Literal['nbn', 'opticomm']

DATA_ORDER_SUMMARY_NETWORK_VALUES: set[DataOrderSummaryNetwork] = { 'nbn', 'opticomm',  }

def check_data_order_summary_network(value: str) -> DataOrderSummaryNetwork:
    if value in DATA_ORDER_SUMMARY_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_SUMMARY_NETWORK_VALUES!r}")
