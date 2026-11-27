from typing import Literal

DfvSupportChannelType = Literal['email', 'in_person', 'online_chat', 'phone_line', 'webform']

DFV_SUPPORT_CHANNEL_TYPE_VALUES: set[DfvSupportChannelType] = { 'email', 'in_person', 'online_chat', 'phone_line', 'webform',  }

def check_dfv_support_channel_type(value: str) -> DfvSupportChannelType:
    if value in DFV_SUPPORT_CHANNEL_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DFV_SUPPORT_CHANNEL_TYPE_VALUES!r}")
