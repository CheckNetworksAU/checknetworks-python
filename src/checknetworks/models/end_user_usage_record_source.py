from typing import Literal

EndUserUsageRecordSource = Literal['api', 'portal', 'sftp']

END_USER_USAGE_RECORD_SOURCE_VALUES: set[EndUserUsageRecordSource] = { 'api', 'portal', 'sftp',  }

def check_end_user_usage_record_source(value: str) -> EndUserUsageRecordSource:
    if value in END_USER_USAGE_RECORD_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_USAGE_RECORD_SOURCE_VALUES!r}")
