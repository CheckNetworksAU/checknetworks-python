from typing import Literal

SetEndUserInvoiceServiceServiceType = Literal['data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user']

SET_END_USER_INVOICE_SERVICE_SERVICE_TYPE_VALUES: set[SetEndUserInvoiceServiceServiceType] = { 'data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user',  }

def check_set_end_user_invoice_service_service_type(value: str) -> SetEndUserInvoiceServiceServiceType:
    if value in SET_END_USER_INVOICE_SERVICE_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_END_USER_INVOICE_SERVICE_SERVICE_TYPE_VALUES!r}")
