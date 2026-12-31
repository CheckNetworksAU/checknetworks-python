from typing import Literal

ServiceUsageServiceType = Literal['data_service', 'fax_plan', 'number', 'residential_line', 'sms_sender', 'trunk', 'voice_application']

SERVICE_USAGE_SERVICE_TYPE_VALUES: set[ServiceUsageServiceType] = { 'data_service', 'fax_plan', 'number', 'residential_line', 'sms_sender', 'trunk', 'voice_application',  }

def check_service_usage_service_type(value: str) -> ServiceUsageServiceType:
    if value in SERVICE_USAGE_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_USAGE_SERVICE_TYPE_VALUES!r}")
