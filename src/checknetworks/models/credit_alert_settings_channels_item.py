from typing import Literal

CreditAlertSettingsChannelsItem = Literal['email', 'sms']

CREDIT_ALERT_SETTINGS_CHANNELS_ITEM_VALUES: set[CreditAlertSettingsChannelsItem] = { 'email', 'sms',  }

def check_credit_alert_settings_channels_item(value: str) -> CreditAlertSettingsChannelsItem:
    if value in CREDIT_ALERT_SETTINGS_CHANNELS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREDIT_ALERT_SETTINGS_CHANNELS_ITEM_VALUES!r}")
