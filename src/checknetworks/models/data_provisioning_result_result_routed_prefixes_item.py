from typing import Literal

DataProvisioningResultResultRoutedPrefixesItem = Literal[27, 28, 29, 30, 32]

DATA_PROVISIONING_RESULT_RESULT_ROUTED_PREFIXES_ITEM_VALUES: set[DataProvisioningResultResultRoutedPrefixesItem] = { 27, 28, 29, 30, 32,  }

def check_data_provisioning_result_result_routed_prefixes_item(value: int) -> DataProvisioningResultResultRoutedPrefixesItem:
    if value in DATA_PROVISIONING_RESULT_RESULT_ROUTED_PREFIXES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RESULT_RESULT_ROUTED_PREFIXES_ITEM_VALUES!r}")
