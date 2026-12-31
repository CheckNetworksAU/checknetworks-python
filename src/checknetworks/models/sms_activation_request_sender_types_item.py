from typing import Literal

SmsActivationRequestSenderTypesItem = Literal['alpha', 'own_number', 'third_party_number']

SMS_ACTIVATION_REQUEST_SENDER_TYPES_ITEM_VALUES: set[SmsActivationRequestSenderTypesItem] = { 'alpha', 'own_number', 'third_party_number',  }

def check_sms_activation_request_sender_types_item(value: str) -> SmsActivationRequestSenderTypesItem:
    if value in SMS_ACTIVATION_REQUEST_SENDER_TYPES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_ACTIVATION_REQUEST_SENDER_TYPES_ITEM_VALUES!r}")
