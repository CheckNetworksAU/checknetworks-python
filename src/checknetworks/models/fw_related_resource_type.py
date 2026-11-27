from typing import Literal

FWRelatedResourceType = Literal['NTD']

FW_RELATED_RESOURCE_TYPE_VALUES: set[FWRelatedResourceType] = { 'NTD',  }

def check_fw_related_resource_type(value: str) -> FWRelatedResourceType:
    if value in FW_RELATED_RESOURCE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FW_RELATED_RESOURCE_TYPE_VALUES!r}")
