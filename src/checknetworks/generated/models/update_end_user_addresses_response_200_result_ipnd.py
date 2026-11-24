from typing import Literal

UpdateEndUserAddressesResponse200ResultIpnd = Literal['applied', 'referred', 'unchanged']

UPDATE_END_USER_ADDRESSES_RESPONSE_200_RESULT_IPND_VALUES: set[UpdateEndUserAddressesResponse200ResultIpnd] = { 'applied', 'referred', 'unchanged',  }

def check_update_end_user_addresses_response_200_result_ipnd(value: str) -> UpdateEndUserAddressesResponse200ResultIpnd:
    if value in UPDATE_END_USER_ADDRESSES_RESPONSE_200_RESULT_IPND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_END_USER_ADDRESSES_RESPONSE_200_RESULT_IPND_VALUES!r}")
