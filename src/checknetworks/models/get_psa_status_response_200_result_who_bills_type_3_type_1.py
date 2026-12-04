from typing import Literal

GetPsaStatusResponse200ResultWhoBillsType3Type1 = Literal['psa', 'us']

GET_PSA_STATUS_RESPONSE_200_RESULT_WHO_BILLS_TYPE_3_TYPE_1_VALUES: set[GetPsaStatusResponse200ResultWhoBillsType3Type1] = { 'psa', 'us',  }

def check_get_psa_status_response_200_result_who_bills_type_3_type_1(value: str) -> GetPsaStatusResponse200ResultWhoBillsType3Type1:
    if value in GET_PSA_STATUS_RESPONSE_200_RESULT_WHO_BILLS_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_PSA_STATUS_RESPONSE_200_RESULT_WHO_BILLS_TYPE_3_TYPE_1_VALUES!r}")
