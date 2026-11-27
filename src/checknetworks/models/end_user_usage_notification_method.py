from typing import Literal

EndUserUsageNotificationMethod = Literal['email', 'sms']

END_USER_USAGE_NOTIFICATION_METHOD_VALUES: set[EndUserUsageNotificationMethod] = { 'email', 'sms',  }

def check_end_user_usage_notification_method(value: str) -> EndUserUsageNotificationMethod:
    if value in END_USER_USAGE_NOTIFICATION_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_USAGE_NOTIFICATION_METHOD_VALUES!r}")
