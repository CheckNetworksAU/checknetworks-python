from typing import Literal

DataServiceUsageNoticesItemMethod = Literal['email', 'sms']

DATA_SERVICE_USAGE_NOTICES_ITEM_METHOD_VALUES: set[DataServiceUsageNoticesItemMethod] = { 'email', 'sms',  }

def check_data_service_usage_notices_item_method(value: str) -> DataServiceUsageNoticesItemMethod:
    if value in DATA_SERVICE_USAGE_NOTICES_ITEM_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_USAGE_NOTICES_ITEM_METHOD_VALUES!r}")
