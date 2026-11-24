from typing import Literal

GetSmsHistoryDirectionItem = Literal['inbound', 'outbound']

GET_SMS_HISTORY_DIRECTION_ITEM_VALUES: set[GetSmsHistoryDirectionItem] = { 'inbound', 'outbound',  }

def check_get_sms_history_direction_item(value: str) -> GetSmsHistoryDirectionItem:
    if value in GET_SMS_HISTORY_DIRECTION_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_SMS_HISTORY_DIRECTION_ITEM_VALUES!r}")
