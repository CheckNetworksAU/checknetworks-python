from typing import Literal

EndUserDetailsUsageNotificationMethodType3Type1 = Literal['email', 'sms']

END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_3_TYPE_1_VALUES: set[EndUserDetailsUsageNotificationMethodType3Type1] = { 'email', 'sms',  }

def check_end_user_details_usage_notification_method_type_3_type_1(value: str) -> EndUserDetailsUsageNotificationMethodType3Type1:
    if value in END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_3_TYPE_1_VALUES!r}")
