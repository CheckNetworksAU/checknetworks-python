from typing import Literal

EndUserUsageRecordGst = Literal['exempt', 'free', 'gst']

END_USER_USAGE_RECORD_GST_VALUES: set[EndUserUsageRecordGst] = { 'exempt', 'free', 'gst',  }

def check_end_user_usage_record_gst(value: str) -> EndUserUsageRecordGst:
    if value in END_USER_USAGE_RECORD_GST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_USAGE_RECORD_GST_VALUES!r}")
