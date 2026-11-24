from typing import Literal

GetDataServiceDiagnosticsResultItem = Literal['failed', 'none', 'passed']

GET_DATA_SERVICE_DIAGNOSTICS_RESULT_ITEM_VALUES: set[GetDataServiceDiagnosticsResultItem] = { 'failed', 'none', 'passed',  }

def check_get_data_service_diagnostics_result_item(value: str) -> GetDataServiceDiagnosticsResultItem:
    if value in GET_DATA_SERVICE_DIAGNOSTICS_RESULT_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICE_DIAGNOSTICS_RESULT_ITEM_VALUES!r}")
