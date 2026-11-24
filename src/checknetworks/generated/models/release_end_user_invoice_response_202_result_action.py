from typing import Literal

ReleaseEndUserInvoiceResponse202ResultAction = Literal['release', 'rerun']

RELEASE_END_USER_INVOICE_RESPONSE_202_RESULT_ACTION_VALUES: set[ReleaseEndUserInvoiceResponse202ResultAction] = { 'release', 'rerun',  }

def check_release_end_user_invoice_response_202_result_action(value: str) -> ReleaseEndUserInvoiceResponse202ResultAction:
    if value in RELEASE_END_USER_INVOICE_RESPONSE_202_RESULT_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RELEASE_END_USER_INVOICE_RESPONSE_202_RESULT_ACTION_VALUES!r}")
