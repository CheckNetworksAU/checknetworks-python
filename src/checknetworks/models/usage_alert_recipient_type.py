from typing import Literal

UsageAlertRecipientType = Literal['email', 'mobile']

USAGE_ALERT_RECIPIENT_TYPE_VALUES: set[UsageAlertRecipientType] = { 'email', 'mobile',  }

def check_usage_alert_recipient_type(value: str) -> UsageAlertRecipientType:
    if value in USAGE_ALERT_RECIPIENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {USAGE_ALERT_RECIPIENT_TYPE_VALUES!r}")
