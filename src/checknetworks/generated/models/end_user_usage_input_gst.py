from typing import Literal

EndUserUsageInputGst = Literal['exempt', 'free', 'gst']

END_USER_USAGE_INPUT_GST_VALUES: set[EndUserUsageInputGst] = { 'exempt', 'free', 'gst',  }

def check_end_user_usage_input_gst(value: str) -> EndUserUsageInputGst:
    if value in END_USER_USAGE_INPUT_GST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_USAGE_INPUT_GST_VALUES!r}")
