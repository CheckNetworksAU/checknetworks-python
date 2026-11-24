from typing import Literal

UpdateUsageAlertBodyChannelsItem = Literal['email', 'sms']

UPDATE_USAGE_ALERT_BODY_CHANNELS_ITEM_VALUES: set[UpdateUsageAlertBodyChannelsItem] = { 'email', 'sms',  }

def check_update_usage_alert_body_channels_item(value: str) -> UpdateUsageAlertBodyChannelsItem:
    if value in UPDATE_USAGE_ALERT_BODY_CHANNELS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_USAGE_ALERT_BODY_CHANNELS_ITEM_VALUES!r}")
