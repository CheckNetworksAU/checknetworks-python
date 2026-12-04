from typing import Literal

IssueEndUserFinalInvoiceResponse200ResultCode = Literal['already_billed_through_end', 'sent_to_psa']

ISSUE_END_USER_FINAL_INVOICE_RESPONSE_200_RESULT_CODE_VALUES: set[IssueEndUserFinalInvoiceResponse200ResultCode] = { 'already_billed_through_end', 'sent_to_psa',  }

def check_issue_end_user_final_invoice_response_200_result_code(value: str) -> IssueEndUserFinalInvoiceResponse200ResultCode:
    if value in ISSUE_END_USER_FINAL_INVOICE_RESPONSE_200_RESULT_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ISSUE_END_USER_FINAL_INVOICE_RESPONSE_200_RESULT_CODE_VALUES!r}")
