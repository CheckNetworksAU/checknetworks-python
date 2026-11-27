from typing import Literal

DidNumberIpndType0Status = Literal['accepted', 'fileRejected', 'rejected', 'waiting']

DID_NUMBER_IPND_TYPE_0_STATUS_VALUES: set[DidNumberIpndType0Status] = { 'accepted', 'fileRejected', 'rejected', 'waiting',  }

def check_did_number_ipnd_type_0_status(value: str) -> DidNumberIpndType0Status:
    if value in DID_NUMBER_IPND_TYPE_0_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_IPND_TYPE_0_STATUS_VALUES!r}")
