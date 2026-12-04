from typing import Literal

GetPsaStatusResponse200ResultStatusType2Type1 = Literal['connected', 'failed']

GET_PSA_STATUS_RESPONSE_200_RESULT_STATUS_TYPE_2_TYPE_1_VALUES: set[GetPsaStatusResponse200ResultStatusType2Type1] = { 'connected', 'failed',  }

def check_get_psa_status_response_200_result_status_type_2_type_1(value: str) -> GetPsaStatusResponse200ResultStatusType2Type1:
    if value in GET_PSA_STATUS_RESPONSE_200_RESULT_STATUS_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_PSA_STATUS_RESPONSE_200_RESULT_STATUS_TYPE_2_TYPE_1_VALUES!r}")
