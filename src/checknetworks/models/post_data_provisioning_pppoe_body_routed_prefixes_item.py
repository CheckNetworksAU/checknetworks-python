from typing import Literal

PostDataProvisioningPppoeBodyRoutedPrefixesItem = Literal[27, 28, 29, 30, 32]

POST_DATA_PROVISIONING_PPPOE_BODY_ROUTED_PREFIXES_ITEM_VALUES: set[PostDataProvisioningPppoeBodyRoutedPrefixesItem] = { 27, 28, 29, 30, 32,  }

def check_post_data_provisioning_pppoe_body_routed_prefixes_item(value: int) -> PostDataProvisioningPppoeBodyRoutedPrefixesItem:
    if value in POST_DATA_PROVISIONING_PPPOE_BODY_ROUTED_PREFIXES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_PROVISIONING_PPPOE_BODY_ROUTED_PREFIXES_ITEM_VALUES!r}")
