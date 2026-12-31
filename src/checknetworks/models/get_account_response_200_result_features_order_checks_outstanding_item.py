from typing import Literal

GetAccountResponse200ResultFeaturesOrderChecksOutstandingItem = Literal['abn_verification', 'credit_check', 'kyc', 'scam_risk_assessment', 'signed_agreement']

GET_ACCOUNT_RESPONSE_200_RESULT_FEATURES_ORDER_CHECKS_OUTSTANDING_ITEM_VALUES: set[GetAccountResponse200ResultFeaturesOrderChecksOutstandingItem] = { 'abn_verification', 'credit_check', 'kyc', 'scam_risk_assessment', 'signed_agreement',  }

def check_get_account_response_200_result_features_order_checks_outstanding_item(value: str) -> GetAccountResponse200ResultFeaturesOrderChecksOutstandingItem:
    if value in GET_ACCOUNT_RESPONSE_200_RESULT_FEATURES_ORDER_CHECKS_OUTSTANDING_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_RESPONSE_200_RESULT_FEATURES_ORDER_CHECKS_OUTSTANDING_ITEM_VALUES!r}")
