from typing import Literal

EndUserInvoiceDelivery = Literal['email', 'none', 'post']

END_USER_INVOICE_DELIVERY_VALUES: set[EndUserInvoiceDelivery] = { 'email', 'none', 'post',  }

def check_end_user_invoice_delivery(value: str) -> EndUserInvoiceDelivery:
    if value in END_USER_INVOICE_DELIVERY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_INVOICE_DELIVERY_VALUES!r}")
