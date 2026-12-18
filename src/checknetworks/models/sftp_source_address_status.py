from typing import Literal

SftpSourceAddressStatus = Literal['blocked', 'live', 'pending']

SFTP_SOURCE_ADDRESS_STATUS_VALUES: set[SftpSourceAddressStatus] = { 'blocked', 'live', 'pending',  }

def check_sftp_source_address_status(value: str) -> SftpSourceAddressStatus:
    if value in SFTP_SOURCE_ADDRESS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SFTP_SOURCE_ADDRESS_STATUS_VALUES!r}")
