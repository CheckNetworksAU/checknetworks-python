from typing import Literal

EndUserDetailsUsageNotificationMethodType1 = Literal['email', 'sms']

END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_1_VALUES: set[EndUserDetailsUsageNotificationMethodType1] = { 'email', 'sms',  }

def check_end_user_details_usage_notification_method_type_1(value: str) -> EndUserDetailsUsageNotificationMethodType1:
    if value in END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_USAGE_NOTIFICATION_METHOD_TYPE_1_VALUES!r}")
