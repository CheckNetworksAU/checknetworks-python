from typing import Literal

DataOrderActionRequiredType0Reason = Literal['appointmentRequired', 'ntdFull', 'provisioningRequired']

DATA_ORDER_ACTION_REQUIRED_TYPE_0_REASON_VALUES: set[DataOrderActionRequiredType0Reason] = { 'appointmentRequired', 'ntdFull', 'provisioningRequired',  }

def check_data_order_action_required_type_0_reason(value: str) -> DataOrderActionRequiredType0Reason:
    if value in DATA_ORDER_ACTION_REQUIRED_TYPE_0_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_ACTION_REQUIRED_TYPE_0_REASON_VALUES!r}")
