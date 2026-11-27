from typing import Literal

EndUserDetailsInvoiceDeliveryType3Type1 = Literal['email', 'none', 'post']

END_USER_DETAILS_INVOICE_DELIVERY_TYPE_3_TYPE_1_VALUES: set[EndUserDetailsInvoiceDeliveryType3Type1] = { 'email', 'none', 'post',  }

def check_end_user_details_invoice_delivery_type_3_type_1(value: str) -> EndUserDetailsInvoiceDeliveryType3Type1:
    if value in END_USER_DETAILS_INVOICE_DELIVERY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_INVOICE_DELIVERY_TYPE_3_TYPE_1_VALUES!r}")
