from typing import Literal

GetAccountReportFormat = Literal['csv', 'json', 'pdf']

GET_ACCOUNT_REPORT_FORMAT_VALUES: set[GetAccountReportFormat] = { 'csv', 'json', 'pdf',  }

def check_get_account_report_format(value: str) -> GetAccountReportFormat:
    if value in GET_ACCOUNT_REPORT_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_REPORT_FORMAT_VALUES!r}")
