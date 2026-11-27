from typing import Literal

SendSmsBulkResponse202ResultMessagesItemStatus = Literal['pending', 'rejected']

SEND_SMS_BULK_RESPONSE_202_RESULT_MESSAGES_ITEM_STATUS_VALUES: set[SendSmsBulkResponse202ResultMessagesItemStatus] = { 'pending', 'rejected',  }

def check_send_sms_bulk_response_202_result_messages_item_status(value: str) -> SendSmsBulkResponse202ResultMessagesItemStatus:
    if value in SEND_SMS_BULK_RESPONSE_202_RESULT_MESSAGES_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEND_SMS_BULK_RESPONSE_202_RESULT_MESSAGES_ITEM_STATUS_VALUES!r}")
