from typing import Literal

DataServiceHealthReportChecksItemResultType2Type1 = Literal['amber', 'green', 'red']

DATA_SERVICE_HEALTH_REPORT_CHECKS_ITEM_RESULT_TYPE_2_TYPE_1_VALUES: set[DataServiceHealthReportChecksItemResultType2Type1] = { 'amber', 'green', 'red',  }

def check_data_service_health_report_checks_item_result_type_2_type_1(value: str) -> DataServiceHealthReportChecksItemResultType2Type1:
    if value in DATA_SERVICE_HEALTH_REPORT_CHECKS_ITEM_RESULT_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_HEALTH_REPORT_CHECKS_ITEM_RESULT_TYPE_2_TYPE_1_VALUES!r}")
