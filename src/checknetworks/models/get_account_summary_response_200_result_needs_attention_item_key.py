from typing import Literal

GetAccountSummaryResponse200ResultNeedsAttentionItemKey = Literal['ceasePending', 'failedHealthCheck', 'ipndAddressNotUpdated', 'numberMissingFromIpnd', 'numberReleaseDeclined', 'orderAwaitingAction', 'portAwaitingCode', 'portRejected', 'suspended']

GET_ACCOUNT_SUMMARY_RESPONSE_200_RESULT_NEEDS_ATTENTION_ITEM_KEY_VALUES: set[GetAccountSummaryResponse200ResultNeedsAttentionItemKey] = { 'ceasePending', 'failedHealthCheck', 'ipndAddressNotUpdated', 'numberMissingFromIpnd', 'numberReleaseDeclined', 'orderAwaitingAction', 'portAwaitingCode', 'portRejected', 'suspended',  }

def check_get_account_summary_response_200_result_needs_attention_item_key(value: str) -> GetAccountSummaryResponse200ResultNeedsAttentionItemKey:
    if value in GET_ACCOUNT_SUMMARY_RESPONSE_200_RESULT_NEEDS_ATTENTION_ITEM_KEY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_SUMMARY_RESPONSE_200_RESULT_NEEDS_ATTENTION_ITEM_KEY_VALUES!r}")
