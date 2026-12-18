from typing import Literal

ListOtpIntegrationsStatusItem = Literal['active', 'all', 'closed', 'paused']

LIST_OTP_INTEGRATIONS_STATUS_ITEM_VALUES: set[ListOtpIntegrationsStatusItem] = { 'active', 'all', 'closed', 'paused',  }

def check_list_otp_integrations_status_item(value: str) -> ListOtpIntegrationsStatusItem:
    if value in LIST_OTP_INTEGRATIONS_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_OTP_INTEGRATIONS_STATUS_ITEM_VALUES!r}")
