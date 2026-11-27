from typing import Literal

DidNumberIpndType0DirectoryListingType3Type1 = Literal['separateAddress', 'serviceAddress', 'unlisted']

DID_NUMBER_IPND_TYPE_0_DIRECTORY_LISTING_TYPE_3_TYPE_1_VALUES: set[DidNumberIpndType0DirectoryListingType3Type1] = { 'separateAddress', 'serviceAddress', 'unlisted',  }

def check_did_number_ipnd_type_0_directory_listing_type_3_type_1(value: str) -> DidNumberIpndType0DirectoryListingType3Type1:
    if value in DID_NUMBER_IPND_TYPE_0_DIRECTORY_LISTING_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_IPND_TYPE_0_DIRECTORY_LISTING_TYPE_3_TYPE_1_VALUES!r}")
