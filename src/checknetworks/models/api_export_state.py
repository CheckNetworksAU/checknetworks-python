from typing import Literal

ApiExportState = Literal['failed', 'queued', 'ready', 'running']

API_EXPORT_STATE_VALUES: set[ApiExportState] = { 'failed', 'queued', 'ready', 'running',  }

def check_api_export_state(value: str) -> ApiExportState:
    if value in API_EXPORT_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {API_EXPORT_STATE_VALUES!r}")
