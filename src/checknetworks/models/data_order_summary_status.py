from typing import Literal

DataOrderSummaryStatus = Literal['Completed', 'Failed', 'InProgress']

DATA_ORDER_SUMMARY_STATUS_VALUES: set[DataOrderSummaryStatus] = { 'Completed', 'Failed', 'InProgress',  }

def check_data_order_summary_status(value: str) -> DataOrderSummaryStatus:
    if value in DATA_ORDER_SUMMARY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_SUMMARY_STATUS_VALUES!r}")
