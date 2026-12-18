from typing import Literal

ListSftpSourceAddressesSort = Literal['-createdAt', '-ipAddress', 'createdAt', 'ipAddress']

LIST_SFTP_SOURCE_ADDRESSES_SORT_VALUES: set[ListSftpSourceAddressesSort] = { '-createdAt', '-ipAddress', 'createdAt', 'ipAddress',  }

def check_list_sftp_source_addresses_sort(value: str) -> ListSftpSourceAddressesSort:
    if value in LIST_SFTP_SOURCE_ADDRESSES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_SFTP_SOURCE_ADDRESSES_SORT_VALUES!r}")
