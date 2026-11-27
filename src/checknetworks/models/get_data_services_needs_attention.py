from typing import Literal

GetDataServicesNeedsAttention = Literal['ceasePending', 'failedHealthCheck', 'suspended']

GET_DATA_SERVICES_NEEDS_ATTENTION_VALUES: set[GetDataServicesNeedsAttention] = { 'ceasePending', 'failedHealthCheck', 'suspended',  }

def check_get_data_services_needs_attention(value: str) -> GetDataServicesNeedsAttention:
    if value in GET_DATA_SERVICES_NEEDS_ATTENTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICES_NEEDS_ATTENTION_VALUES!r}")
