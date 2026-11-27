from typing import Literal

CreateUsageAlertBodyChannelsItem = Literal['email', 'sms']

CREATE_USAGE_ALERT_BODY_CHANNELS_ITEM_VALUES: set[CreateUsageAlertBodyChannelsItem] = { 'email', 'sms',  }

def check_create_usage_alert_body_channels_item(value: str) -> CreateUsageAlertBodyChannelsItem:
    if value in CREATE_USAGE_ALERT_BODY_CHANNELS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_USAGE_ALERT_BODY_CHANNELS_ITEM_VALUES!r}")
