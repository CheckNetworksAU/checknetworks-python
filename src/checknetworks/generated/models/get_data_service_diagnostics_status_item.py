from typing import Literal

GetDataServiceDiagnosticsStatusItem = Literal['accepted', 'cancelled', 'completed', 'in_progress', 'rejected']

GET_DATA_SERVICE_DIAGNOSTICS_STATUS_ITEM_VALUES: set[GetDataServiceDiagnosticsStatusItem] = { 'accepted', 'cancelled', 'completed', 'in_progress', 'rejected',  }

def check_get_data_service_diagnostics_status_item(value: str) -> GetDataServiceDiagnosticsStatusItem:
    if value in GET_DATA_SERVICE_DIAGNOSTICS_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICE_DIAGNOSTICS_STATUS_ITEM_VALUES!r}")
