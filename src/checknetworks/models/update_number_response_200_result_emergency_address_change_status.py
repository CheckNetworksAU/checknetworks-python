from typing import Literal

UpdateNumberResponse200ResultEmergencyAddressChangeStatus = Literal['pending']

UPDATE_NUMBER_RESPONSE_200_RESULT_EMERGENCY_ADDRESS_CHANGE_STATUS_VALUES: set[UpdateNumberResponse200ResultEmergencyAddressChangeStatus] = { 'pending',  }

def check_update_number_response_200_result_emergency_address_change_status(value: str) -> UpdateNumberResponse200ResultEmergencyAddressChangeStatus:
    if value in UPDATE_NUMBER_RESPONSE_200_RESULT_EMERGENCY_ADDRESS_CHANGE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_NUMBER_RESPONSE_200_RESULT_EMERGENCY_ADDRESS_CHANGE_STATUS_VALUES!r}")
