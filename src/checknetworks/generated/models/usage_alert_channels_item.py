from typing import Literal

UsageAlertChannelsItem = Literal['email', 'sms']

USAGE_ALERT_CHANNELS_ITEM_VALUES: set[UsageAlertChannelsItem] = { 'email', 'sms',  }

def check_usage_alert_channels_item(value: str) -> UsageAlertChannelsItem:
    if value in USAGE_ALERT_CHANNELS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {USAGE_ALERT_CHANNELS_ITEM_VALUES!r}")
