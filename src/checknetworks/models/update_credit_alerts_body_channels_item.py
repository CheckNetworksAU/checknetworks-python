from typing import Literal

UpdateCreditAlertsBodyChannelsItem = Literal['email', 'sms']

UPDATE_CREDIT_ALERTS_BODY_CHANNELS_ITEM_VALUES: set[UpdateCreditAlertsBodyChannelsItem] = { 'email', 'sms',  }

def check_update_credit_alerts_body_channels_item(value: str) -> UpdateCreditAlertsBodyChannelsItem:
    if value in UPDATE_CREDIT_ALERTS_BODY_CHANNELS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_CREDIT_ALERTS_BODY_CHANNELS_ITEM_VALUES!r}")
