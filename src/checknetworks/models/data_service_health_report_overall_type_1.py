from typing import Literal

DataServiceHealthReportOverallType1 = Literal['amber', 'green', 'red']

DATA_SERVICE_HEALTH_REPORT_OVERALL_TYPE_1_VALUES: set[DataServiceHealthReportOverallType1] = { 'amber', 'green', 'red',  }

def check_data_service_health_report_overall_type_1(value: str) -> DataServiceHealthReportOverallType1:
    if value in DATA_SERVICE_HEALTH_REPORT_OVERALL_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_HEALTH_REPORT_OVERALL_TYPE_1_VALUES!r}")
