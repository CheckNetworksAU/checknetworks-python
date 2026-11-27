from typing import Literal

DataServiceQualificationResourcesItemType = Literal['copperPair', 'port']

DATA_SERVICE_QUALIFICATION_RESOURCES_ITEM_TYPE_VALUES: set[DataServiceQualificationResourcesItemType] = { 'copperPair', 'port',  }

def check_data_service_qualification_resources_item_type(value: str) -> DataServiceQualificationResourcesItemType:
    if value in DATA_SERVICE_QUALIFICATION_RESOURCES_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_QUALIFICATION_RESOURCES_ITEM_TYPE_VALUES!r}")
