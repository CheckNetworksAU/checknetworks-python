from typing import Literal

ApiExportFormat = Literal['csv', 'ndjson']

API_EXPORT_FORMAT_VALUES: set[ApiExportFormat] = { 'csv', 'ndjson',  }

def check_api_export_format(value: str) -> ApiExportFormat:
    if value in API_EXPORT_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {API_EXPORT_FORMAT_VALUES!r}")
