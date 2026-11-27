from typing import Literal

ListPaymentChargesStatus = Literal['errored', 'failed', 'open', 'reversed', 'succeeded']

LIST_PAYMENT_CHARGES_STATUS_VALUES: set[ListPaymentChargesStatus] = { 'errored', 'failed', 'open', 'reversed', 'succeeded',  }

def check_list_payment_charges_status(value: str) -> ListPaymentChargesStatus:
    if value in LIST_PAYMENT_CHARGES_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENT_CHARGES_STATUS_VALUES!r}")
