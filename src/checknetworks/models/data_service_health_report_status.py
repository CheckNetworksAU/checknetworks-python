from typing import Literal

DataServiceHealthReportStatus = Literal['complete', 'pending']

DATA_SERVICE_HEALTH_REPORT_STATUS_VALUES: set[DataServiceHealthReportStatus] = { 'complete', 'pending',  }

def check_data_service_health_report_status(value: str) -> DataServiceHealthReportStatus:
    if value in DATA_SERVICE_HEALTH_REPORT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_HEALTH_REPORT_STATUS_VALUES!r}")
