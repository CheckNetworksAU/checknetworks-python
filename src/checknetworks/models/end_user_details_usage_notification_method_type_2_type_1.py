from typing import Literal

EndUserDetailsUsageNotificationMethodType2Type1 = Literal['email', 'sms']

END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_2_TYPE_1_VALUES: set[EndUserDetailsUsageNotificationMethodType2Type1] = { 'email', 'sms',  }

def check_end_user_details_usage_notification_method_type_2_type_1(value: str) -> EndUserDetailsUsageNotificationMethodType2Type1:
    if value in END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_2_TYPE_1_VALUES!r}")
