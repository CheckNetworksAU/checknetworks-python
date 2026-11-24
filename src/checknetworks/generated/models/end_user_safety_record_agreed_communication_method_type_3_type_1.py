from typing import Literal

EndUserSafetyRecordAgreedCommunicationMethodType3Type1 = Literal['email', 'online_chat', 'phone', 'post', 'sms', 'webform']

END_USER_SAFETY_RECORD_AGREED_COMMUNICATION_METHOD_TYPE_3_TYPE_1_VALUES: set[EndUserSafetyRecordAgreedCommunicationMethodType3Type1] = { 'email', 'online_chat', 'phone', 'post', 'sms', 'webform',  }

def check_end_user_safety_record_agreed_communication_method_type_3_type_1(value: str) -> EndUserSafetyRecordAgreedCommunicationMethodType3Type1:
    if value in END_USER_SAFETY_RECORD_AGREED_COMMUNICATION_METHOD_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_AGREED_COMMUNICATION_METHOD_TYPE_3_TYPE_1_VALUES!r}")
