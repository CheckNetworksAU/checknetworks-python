from typing import Literal

CreateSmsActivationRequestBodySenderTypesItem = Literal['alpha', 'own_number', 'third_party_number']

CREATE_SMS_ACTIVATION_REQUEST_BODY_SENDER_TYPES_ITEM_VALUES: set[CreateSmsActivationRequestBodySenderTypesItem] = { 'alpha', 'own_number', 'third_party_number',  }

def check_create_sms_activation_request_body_sender_types_item(value: str) -> CreateSmsActivationRequestBodySenderTypesItem:
    if value in CREATE_SMS_ACTIVATION_REQUEST_BODY_SENDER_TYPES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_SMS_ACTIVATION_REQUEST_BODY_SENDER_TYPES_ITEM_VALUES!r}")
