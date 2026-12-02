from typing import Literal

InterconnectTagHolderType = Literal['networkSite', 'service']

INTERCONNECT_TAG_HOLDER_TYPE_VALUES: set[InterconnectTagHolderType] = { 'networkSite', 'service',  }

def check_interconnect_tag_holder_type(value: str) -> InterconnectTagHolderType:
    if value in INTERCONNECT_TAG_HOLDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INTERCONNECT_TAG_HOLDER_TYPE_VALUES!r}")
