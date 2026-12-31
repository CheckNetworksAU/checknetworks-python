from typing import Literal

GetAccountSummaryResponse200ResultSmsActivationStatus = Literal['active', 'declined', 'in_review', 'not_requested', 'requested', 'suspended']

GET_ACCOUNT_SUMMARY_RESPONSE_200_RESULT_SMS_ACTIVATION_STATUS_VALUES: set[GetAccountSummaryResponse200ResultSmsActivationStatus] = { 'active', 'declined', 'in_review', 'not_requested', 'requested', 'suspended',  }

def check_get_account_summary_response_200_result_sms_activation_status(value: str) -> GetAccountSummaryResponse200ResultSmsActivationStatus:
    if value in GET_ACCOUNT_SUMMARY_RESPONSE_200_RESULT_SMS_ACTIVATION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_SUMMARY_RESPONSE_200_RESULT_SMS_ACTIVATION_STATUS_VALUES!r}")
