from typing import Literal

DataOrderSummaryActionRequiredType2Type1 = Literal['appointmentRequired', 'ntdFull']

DATA_ORDER_SUMMARY_ACTION_REQUIRED_TYPE_2_TYPE_1_VALUES: set[DataOrderSummaryActionRequiredType2Type1] = { 'appointmentRequired', 'ntdFull',  }

def check_data_order_summary_action_required_type_2_type_1(value: str) -> DataOrderSummaryActionRequiredType2Type1:
    if value in DATA_ORDER_SUMMARY_ACTION_REQUIRED_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_SUMMARY_ACTION_REQUIRED_TYPE_2_TYPE_1_VALUES!r}")
