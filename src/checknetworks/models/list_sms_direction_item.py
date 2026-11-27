from typing import Literal

ListSmsDirectionItem = Literal['inbound', 'outbound']

LIST_SMS_DIRECTION_ITEM_VALUES: set[ListSmsDirectionItem] = { 'inbound', 'outbound',  }

def check_list_sms_direction_item(value: str) -> ListSmsDirectionItem:
    if value in LIST_SMS_DIRECTION_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_SMS_DIRECTION_ITEM_VALUES!r}")
