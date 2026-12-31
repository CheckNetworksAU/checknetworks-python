from typing import Literal

TransferAuthorityVerifiedBy = Literal['callBack', 'existingContact', 'oneTimeCode', 'other', 'photoId']

TRANSFER_AUTHORITY_VERIFIED_BY_VALUES: set[TransferAuthorityVerifiedBy] = { 'callBack', 'existingContact', 'oneTimeCode', 'other', 'photoId',  }

def check_transfer_authority_verified_by(value: str) -> TransferAuthorityVerifiedBy:
    if value in TRANSFER_AUTHORITY_VERIFIED_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSFER_AUTHORITY_VERIFIED_BY_VALUES!r}")
