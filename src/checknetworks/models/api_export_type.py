from typing import Literal

ApiExportType = Literal['cdrs', 'dataUsage', 'invoiceLines', 'sms']

API_EXPORT_TYPE_VALUES: set[ApiExportType] = { 'cdrs', 'dataUsage', 'invoiceLines', 'sms',  }

def check_api_export_type(value: str) -> ApiExportType:
    if value in API_EXPORT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {API_EXPORT_TYPE_VALUES!r}")
