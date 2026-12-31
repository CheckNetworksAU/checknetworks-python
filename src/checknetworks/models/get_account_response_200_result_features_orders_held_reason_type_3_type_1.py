from typing import Literal

GetAccountResponse200ResultFeaturesOrdersHeldReasonType3Type1 = Literal['account_security', 'calling_pattern', 'credit', 'spend_velocity', 'suspended']

GET_ACCOUNT_RESPONSE_200_RESULT_FEATURES_ORDERS_HELD_REASON_TYPE_3_TYPE_1_VALUES: set[GetAccountResponse200ResultFeaturesOrdersHeldReasonType3Type1] = { 'account_security', 'calling_pattern', 'credit', 'spend_velocity', 'suspended',  }

def check_get_account_response_200_result_features_orders_held_reason_type_3_type_1(value: str) -> GetAccountResponse200ResultFeaturesOrdersHeldReasonType3Type1:
    if value in GET_ACCOUNT_RESPONSE_200_RESULT_FEATURES_ORDERS_HELD_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_RESPONSE_200_RESULT_FEATURES_ORDERS_HELD_REASON_TYPE_3_TYPE_1_VALUES!r}")
