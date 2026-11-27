from typing import Literal

DataServiceHealthReportNetwork = Literal['nbn', 'opticomm']

DATA_SERVICE_HEALTH_REPORT_NETWORK_VALUES: set[DataServiceHealthReportNetwork] = { 'nbn', 'opticomm',  }

def check_data_service_health_report_network(value: str) -> DataServiceHealthReportNetwork:
    if value in DATA_SERVICE_HEALTH_REPORT_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_HEALTH_REPORT_NETWORK_VALUES!r}")
