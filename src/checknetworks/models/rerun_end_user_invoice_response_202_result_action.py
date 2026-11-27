from typing import Literal

RerunEndUserInvoiceResponse202ResultAction = Literal['release', 'rerun']

RERUN_END_USER_INVOICE_RESPONSE_202_RESULT_ACTION_VALUES: set[RerunEndUserInvoiceResponse202ResultAction] = { 'release', 'rerun',  }

def check_rerun_end_user_invoice_response_202_result_action(value: str) -> RerunEndUserInvoiceResponse202ResultAction:
    if value in RERUN_END_USER_INVOICE_RESPONSE_202_RESULT_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RERUN_END_USER_INVOICE_RESPONSE_202_RESULT_ACTION_VALUES!r}")
