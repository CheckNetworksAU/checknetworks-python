from typing import Literal

CreditAlertRecipientType = Literal['email', 'mobile']

CREDIT_ALERT_RECIPIENT_TYPE_VALUES: set[CreditAlertRecipientType] = { 'email', 'mobile',  }

def check_credit_alert_recipient_type(value: str) -> CreditAlertRecipientType:
    if value in CREDIT_ALERT_RECIPIENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREDIT_ALERT_RECIPIENT_TYPE_VALUES!r}")
